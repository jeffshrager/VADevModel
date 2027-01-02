"""Numseq: is the view etched by synchrony? A parent leads attention along the fingers while saying the count.

  python numseq.py KIND REPLICATE STEPS

Time runs in moments. Attention is led to a thing and rests there for two to four moments before it is led on.
  in step    each word comes in the moment after attention arrives at a finger
  out        the same words, in the same order, with the same gaps, but running on their own clock
  apart      the words alone, and the leading alone in silence, one after the other
Every learner gets "one two three four five" always in order and is always led along the fingers in order. In
three scenes in ten the parent goes quiet after one to four words. Fingers look different each time, so looks
cannot say which is which. There are also other lines and heaps, led along in the same way, with other names in
step, or with nothing said.
  +songs     two scenes in ten are songs: "one" to "ten", or "do re mi fa so la ti", sung alone with nothing attended
             to. Numbers above five, and do re mi, are never met together with things. Exploratory."""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h
from row_model import RowLearner, loss_fn

KINDS = ('in', 'out', 'apart', 'in+songs', 'out+songs')
SOLFA = [w.W[x] for x in ('this', 'is', 'row', 'count', 'start', 'next', 'previous')]   # seven words used for nothing else here: do re mi fa so la ti
SONGS = dict(number=list(range(1, 11)), solfa=SOLFA)
gaps = lambda R, n: [R.randrange(2, 5) for _ in range(n)]

def play(e, n, rest, step, words, lead=True):
    """rest: moments spent at each thing. words: {moment: word}. step(j): how attention goes to thing j."""
    t = 0
    for j in range(n):
        for k in range(rest[j]):
            arrive = lead and k == 0
            e.step(j if lead else None, step(j) if arrive else 'none', words.get(t, w.SIL), w.CARE_ZERO if arrive else w.CARE_NONE); t += 1
    return e

def along(R):
    way = R.choice(('left', 'right')); return lambda j: way if j else 'jump'
def looks(e, R, n, base):
    extra = h.vec(R)
    for i in range(n): e.vec[i] = torch.tensor([a + b + c for a, b, c in zip(base, extra, h.vec(R))] if base else h.vec(R)).numpy()

def hand(R, kind):
    e = w.Episode(R); rest = gaps(R, 5); looks(e, R, 5, h.SKIN); said = R.randrange(1, 5) if R.random() < .3 else 5
    if kind.startswith('in'): at = [sum(rest[:j]) + 1 for j in range(5)]
    else:                                                                      # the words' own clock
        while True:
            g = gaps(R, 5); at = [sum(g[:j]) for j in range(5)]; shift = R.randrange(0, 4); at = [a + shift for a in at]
            if at[-1] < sum(rest): break
    words = {a: k + 1 for k, a in enumerate(at) if k < said}
    if kind != 'apart': return play(e, 5, rest, along(R), words)
    for lead in R.sample((True, False), 2): play(e, 5, rest, along(R), {} if lead else words, lead)
    return e

def other(R):
    e = w.Episode(R); line = R.random() < .5; n = R.randrange(3, 8); rest = gaps(R, n); looks(e, R, n, R.choice(h.SORT) if line else None)
    names = w.names_for(R, n); words = {} if R.random() < .5 else {sum(rest[:j]) + 1: names[j] for j in range(n)}
    return play(e, n, rest, along(R) if line else lambda j: 'jump', words)

def song(R):
    e = w.Episode(R); s = R.choice(list(SONGS.values())); n = len(s); rest = gaps(R, n)
    return play(e, n, rest, None, {sum(rest[:j]) + 1: s[j] for j in range(n)}, lead=False)

def scene(R, kind):
    if 'songs' in kind and R.random() < .2: return song(R)
    return hand(R, kind) if R.random() < .5 else other(R)

# ---- test: the parent leads and counts up to three, then falls silent; attention waits, and is then led on

def meet(R, thing, said, n=7, words=SONGS['number']):
    """Returns the scene, the moments just after arriving at each thing, and the moments of waiting at the third."""
    e = w.Episode(R); n = 5 if thing == 'hand' else n; rest = gaps(R, n); rest[2] = 7
    looks(e, R, n, h.SKIN if thing == 'hand' else h.SORT[0] if thing == 'known line' else None)
    at = [sum(rest[:j]) for j in range(n)]
    return play(e, n, rest, (lambda j: 'jump') if thing == 'heap' else along(R), {at[j] + 1: words[j] for j in range(said)}), at, list(range(at[2] + 2, at[2] + 6))

@torch.no_grad()
def listen(m, thing, said, N=300):
    R = random.Random(f'{thing}{said}'); S = [meet(R, thing, said) for _ in range(N)]
    p = m({k: torch.from_numpy(v) for k, v in w.collate([e for e, _, _ in S]).items()})['word'].softmax(-1)[..., 1:w.NNUM + 1]
    arrive = torch.stack([p[i, a] for i, (_, a, _) in enumerate(S)]); wait = torch.stack([p[i, b] for i, (_, _, b) in enumerate(S)])
    f = lambda q: dict(any=q.sum(-1).mean(0).tolist(), share=(q / q.sum(-1, keepdim=True)).mean(0)[:, :6].tolist())
    return dict(arrive=f(arrive), wait=f(wait))

def main(kind, rep, steps, out):
    torch.set_num_threads(1); torch.manual_seed(rep); R = random.Random(f'{rep}-{kind}-numseq'); t0 = last = time.time()
    m = RowLearner(d=64, layers=2, heads=4); opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(1, steps + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * max(.05, 1 - s / steps)
        x = {k: torch.from_numpy(v) for k, v in w.collate([scene(R, kind) for _ in range(64)]).items()}
        loss = loss_fn(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {kind} {rep} step {s} loss {loss.item():.3f}', flush=True)
    m.eval(); res = {f'{t}|{k}': listen(m, t, k) for t in ('hand', 'blocks', 'known line', 'heap') for k in (0, 1, 3)}
    f = f'{out}/numseq_{kind}_r{rep}'; json.dump(dict(kind=kind, rep=rep, steps=steps, res=res), open(f + '.json', 'w'), indent=1)
    torch.save(dict(model=m.state_dict(), kind=kind, rep=rep, steps=steps), f + '.pt'); print(kind, rep, f'{time.time() - t0:.0f}s loss {loss.item():.3f}')

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('kind', choices=KINDS); a.add_argument('rep', type=int); a.add_argument('steps', type=int)
    a.add_argument('--out', default='runs/numseq1'); a = a.parse_args(); os.makedirs(a.out, exist_ok=True); main(a.kind, a.rep, a.steps, a.out)
