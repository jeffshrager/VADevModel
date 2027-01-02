"""One thing, two views. python duck_rabbit.py REPLICATE

"One, two, three ..." along some things. Counting things, four comes next. Counting a beat, one comes again. Up to there
all is the same; what comes next depends on the view. Each learner is raised with both, on different ground:
  on       led along two to seven fingers, each getting the next word of a song (sequencing)
  over     led along five to seven things of another sort, to the first three words of a song, over and over (starting over)
The same fifty songs are used for both, equally often. Forty more are only ever sung alone. Other lines get ordinary names
at odd moments, or nothing. No scene ever has things of both grounds, and no other line ever has a song.
Tests, the parent saying three words and then leading on in silence, the learner speaking and hearing itself:
  cued     a row of a sort never met, in which only the first thing looks like one ground or the other. All else the same
  glance   the same row with no such thing in it, after a silent glance at one thing of either ground
  plain    the same row with no cue
  morph    a row whose look lies between the two grounds, from one (0) to the other (1)
Each row is classed by all four words the learner says: on (4 5 6 7), over (1 2 3 1), mush (song words, one to a thing, but
passing from one way to the other, or otherwise out of order), loose (anything else). At the fourth thing: the chance given to word
four and to word one. Words are the likeliest ones, or, in 'drawn', drawn by chance."""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q, numseq_many as y
from row_model import RowLearner, loss_fn
ON, OVER = h.SKIN, h.SORT[0]; LED, UNLED = y.SONGS[:50], y.SONGS[50:90]
mix = lambda a: [(1 - a) * p + a * r for p, r in zip(ON, OVER)]

def row(R, n, base, words, rest=None):
    e = w.Episode(R); rest = rest or q.gaps(R, n); q.looks(e, R, n, base); return q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: x for j, x in enumerate(words)})
def scene(R):
    u = R.random()
    if u < .3: return y.sung(R, R.choice(y.SONGS[:90]))
    s = R.choice(LED)
    if u < .5: n = R.randint(2, 7); return row(R, n, ON, s[:n])
    if u < .7: n = R.randint(5, 7); return row(R, n, OVER, [s[j % 3] for j in range(n)])
    e = w.Episode(R); n = R.randint(3, 7); rest = q.gaps(R, n); q.looks(e, R, n, R.choice(h.SORT[2:])); T = sum(rest)
    return q.play(e, n, rest, q.along(R), dict(zip(sorted(R.sample(range(1, T + 1), n)), w.names_for(R, n))) if R.random() < .5 else {})

def case(R, s, test, cue):
    """Everything but the cue is drawn first, so that the same R gives the same row under every cue."""
    e = w.Episode(R); n = 7; rest = q.gaps(R, n); base = h.vec(R); step = q.along(R); q.looks(e, R, n, mix(cue) if test == 'morph' else base); near = row(random.Random(R.random()), 1, mix(cue or 0), ()).vec[0]; off = 0
    if test == 'cued': e.vec[0] = near
    if test == 'glance': e.vec[7] = near; [e.step(7, 'jump' if i == 0 else 'none', w.SIL, w.CARE_ZERO if i == 0 else w.CARE_NONE) for i in range(3)]; off = 3
    q.play(e, n, rest, step, {sum(rest[:j]) + 1: s[j] for j in range(3)}); return e, [off + sum(rest[:j]) for j in range(n + 1)]
def sort(said, s):
    if any(len(x) != 1 or x[0][0] != 1 for x in said): return 'loose'
    v = [x[0][1] for x in said]
    return 'on' if v == s[3:7] else 'over' if v == [s[0], s[1], s[2], s[0]] else 'mush' if all(x in s for x in v) else 'loose'
@torch.no_grad()
def ask(m, songs, test, cue, N=200, draw=False):
    R = random.Random(f'duck{test}'); G = torch.Generator().manual_seed(1); S = [(s, *case(random.Random(f'{test if test != "morph" else "m"}{i}'), s, test, cue)) for i in range(N) for s in [songs[i % len(songs)]]]
    x = {k: torch.from_numpy(v) for k, v in w.collate([e for _, e, _ in S]).items()}; begin = torch.tensor([a[2] + 2 for *_, a in S]); end = x['on'].sum(1); four = torch.tensor([a[3] for *_, a in S]); I = torch.arange(N); P = None
    for t in range(int(begin.min()), x['word'].shape[1]):
        p = m({k: v[:, :t] for k, v in x.items()})['word'][:, -1].softmax(-1); P = torch.zeros(N, p.shape[1]) if P is None else P; hit = four + 1 == t; P[hit] = p[hit]
        c = torch.multinomial(p, 1, generator=G)[:, 0] if draw else p.argmax(-1); x['word'][:, t] = torch.where((t >= begin) & (t < end), c, x['word'][:, t])
    K = [sort([[(t - a[j], int(x['word'][i, t])) for t in range(a[j], a[j + 1]) if x['word'][i, t]] for j in range(3, 7)], s) for i, (s, _, a) in enumerate(S)]
    on = P[I, torch.tensor([s[3] for s, *_ in S])]; ov = P[I, torch.tensor([s[0] for s, *_ in S])]; share = ov / (on + ov).clamp_min(1e-9)
    return dict({k: K.count(k) / N for k in ('on', 'over', 'mush', 'loose')}, four=float(on.mean()), one=float(ov.mean()), undecided=float(((share > .2) & (share < .8)).float().mean()))
def exam(m, full=False):
    m.eval(); r = {}
    for n, S in (('led', LED), ('unled', UNLED)):
        for t in ('cued', 'glance'):
            for c in (0, 1): r[f'{n} {t} {"over" if c else "on"}'] = ask(m, S, t, c)
        r[f'{n} ground on'] = ask(m, S, 'morph', 0); r[f'{n} ground over'] = ask(m, S, 'morph', 1)
        if full:
            r[f'{n} plain'] = ask(m, S, 'plain', None)
            for i in range(0, 9): r[f'{n} morph {i / 8}'] = ask(m, S, 'morph', i / 8); r[f'{n} morph {i / 8} drawn'] = ask(m, S, 'morph', i / 8, draw=True)
            for c in (0, 1): r[f'{n} cued {"over" if c else "on"} drawn'] = ask(m, S, 'cued', c, draw=True)
    m.train(); return r
show = lambda r: ' | '.join(f"{k}: " + ' '.join(f'{100 * v[a]:.0f}' for a in ('on', 'over', 'mush', 'loose')) for k, v in r.items())

def main(a):
    torch.set_num_threads(1); torch.manual_seed(a.rep); R = random.Random(f'{a.rep}-duck'); t0 = last = time.time(); hist = []; m = RowLearner(d=64, layers=2, heads=4); opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01); os.makedirs(a.out, exist_ok=True)
    for s in range(1, a.steps + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * min(1, max(.05, (a.steps - s) / 1500))
        x = {k: torch.from_numpy(v) for k, v in w.collate([scene(R) for _ in range(64)]).items()}; l = loss_fn(m(x), x); opt.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {a.rep} step {s} loss {l.item():.3f}', flush=True)
        if s % 1500 == 0 or s == a.steps: hist.append(dict(step=s, tests=exam(m, s == a.steps))); print(a.rep, s, f'{time.time() - t0:.0f}s', show(hist[-1]['tests']), flush=True)
    json.dump(dict(rep=a.rep, hist=hist), open(f'{a.out}/duck_r{a.rep}.json', 'w'), indent=1); torch.save(dict(model=m.state_dict()), f'{a.out}/duck_r{a.rep}.pt')
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('rep', type=int); p.add_argument('--steps', type=int, default=6000); p.add_argument('--out', default='runs/duck1'); main(p.parse_args())
