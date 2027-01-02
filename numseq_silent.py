"""Does being led along bring on the count, with no sound and no help from looks? python numseq_silent.py HOW REPLICATE

Every scene, counted or not, is about a kind of thing never met before or again, so looks tell nothing. Counted: attention
goes steadily one way, with "one" to "seven" in step, over two to seven things. Uncounted: at each step attention goes left,
right or jumps, at random, with nothing said or ordinary names out of step. Ninety songs are also heard alone.
HOW = first   the parent always begins the count at the first thing
      late    in four counted scenes of ten the parent is silent at first and comes in at the second, fourth or sixth thing
              with the word that belongs there; never at the third, fifth or seventh
      sound   the mirror of late: in four of ten the parent is already singing, with nothing attended to, and takes up the
              child's attention at the second, fourth or sixth word
      turns   late and sound by turns: one batch of 64 scenes the one, the next batch the other
      random  late or sound at random, scene by scene. In both, as in late and sound, six counted scenes of ten start together
Test: the parent leads along seven things and never speaks. At each thing, had the learner heard nothing until now, what
word does it expect? Also with the learner speaking and hearing itself. 'steady' or 'random' is how attention goes."""
import argparse, collections, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q, numseq_many as y
from row_model import RowLearner, loss_fn

y.KNOWN = 90
def wander(R):
    z = ['jump'] + [R.choice(('left', 'right', 'jump')) for _ in range(6)]; return lambda j: z[j]
def joined(R, n, b, said=None, look=None):
    """The song runs from its start; attention is taken up at thing b (0 is the first). said: how many words are heard."""
    e = w.Episode(R); rest = q.gaps(R, n); q.looks(e, R, n, look or h.vec(R)); way = q.along(R); t = 0
    for j in range(n):
        for k in range(rest[j]):
            new = j >= b and k == 0
            e.step(j if j >= b else None, way(j - b) if new else 'none', j + 1 if k == 1 and j < (n if said is None else said) else w.SIL, w.CARE_ZERO if new else w.CARE_NONE)
    return e, [sum(rest[:j]) for j in range(n + 1)]
def led(R, how):
    n = R.randint(2, 7); b = R.choice([k for k in (1, 3, 5) if k < n]) if how != 'first' and R.random() < .4 else 0
    if how == 'random': how = R.choice(('late', 'sound'))
    if b and how == 'sound': return joined(R, n, b)[0]
    e = w.Episode(R); rest = q.gaps(R, n); q.looks(e, R, n, h.vec(R))
    return q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: j + 1 for j in range(b, n)})
def other(R):
    e = w.Episode(R); n = R.randint(2, 7); rest = q.gaps(R, n); q.looks(e, R, n, h.vec(R)); names = w.names_for(R, n)
    return q.play(e, n, rest, wander(R), {} if R.random() < .5 else dict(zip(sorted(R.sample(range(1, sum(rest) + 1), n)), names)))
def scene(R, how):
    u = R.random(); return y.sung(R, list(range(1, 8)) if R.random() < .2 else R.choice(y.SONGS[:90])) if u < .35 else led(R, how) if u < .7 else other(R)

@torch.no_grad()
def exam(m, N=200):
    m.eval(); r = {}
    for way in ('steady', 'random'):
        R = random.Random('silent' + way); E, At = [], []
        for _ in range(N):
            e = w.Episode(R); rest = q.gaps(R, 7); q.looks(e, R, 7, h.vec(R)); E.append(q.play(e, 7, rest, q.along(R) if way == 'steady' else wander(R), {})); At.append([sum(rest[:j]) for j in range(8)])
        x = {a: torch.from_numpy(v) for a, v in w.collate(E).items()}; p = m(x)['word'].softmax(-1); on = x['on']; mid = []
        for j in range(7):
            z = torch.stack([p[i, At[i][j]] for i in range(N)]); b = z[:, 1:].argmax(-1) + 1; a = z.argmax(-1)
            mid.append(dict(any=float((1 - z[:, 0]).mean()), says_place=float((a == j + 1).float().mean()), says_one=float((a == 1).float().mean()), under_place=float((b == j + 1).float().mean()), under_one=float((b == 1).float().mean()), under_two=float((b == 2).float().mean())))
        for t in range(1, x['word'].shape[1]):
            a = m({k: v[:, :t] for k, v in x.items()})['word'][:, -1].argmax(-1); x['word'][:, t] = torch.where(on[:, t], a, x['word'][:, t])
        C = collections.Counter(' '.join('+'.join(str(int(v)) if v < 13 else 'n' for v in x['word'][i, a:b] if v) or '-' for a, b in zip(At[i], At[i][1:])) for i in range(N))
        r[way] = dict(things=mid, aloud=C.most_common(5))
    m.train(); return r
def show(r): return ' || '.join(way + ' expects(any) ' + ' '.join(f"{100 * t['any']:.0f}" for t in v['things']) + ' ; likeliest is its place ' + ' '.join(f"{100 * t['under_place']:.0f}" for t in v['things']) + ' ; is one ' + ' '.join(f"{100 * t['under_one']:.0f}" for t in v['things']) for way, v in r.items())

def main(a):
    torch.set_num_threads(1); torch.manual_seed(a.rep); R = random.Random(f'{a.rep}-{a.how}-silent'); t0 = last = time.time(); hist = []
    m = RowLearner(d=64, layers=2, heads=4); opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(1, a.steps + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * min(1, max(.05, (a.steps - s) / 1500))
        x = {k: torch.from_numpy(v) for k, v in w.collate([scene(R, ('late', 'sound')[s % 2] if a.how == 'turns' else a.how) for _ in range(64)]).items()}
        loss = loss_fn(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {a.how} {a.rep} step {s} loss {loss.item():.3f}', flush=True)
        if s % 1500 == 0 or s == a.steps: hist.append(dict(step=s, **exam(m))); print(a.how, a.rep, s, f'{time.time() - t0:.0f}s', show({k: v for k, v in hist[-1].items() if k != 'step'}), flush=True)
    f = f'{a.out}/{a.how}_r{a.rep}'; json.dump(dict(how=a.how, rep=a.rep, hist=hist), open(f + '.json', 'w'), indent=1); torch.save(dict(model=m.state_dict()), f + '.pt')
    for way in ('steady', 'random'): print(a.how, a.rep, 'ALOUD', way, hist[-1][way]['aloud'], flush=True)

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('how', choices=('first', 'late', 'sound', 'turns', 'random')); p.add_argument('rep', type=int); p.add_argument('--steps', type=int, default=9000); p.add_argument('--out', default='runs/silent1')
    a = p.parse_args(); os.makedirs(a.out, exist_ok=True); main(a)
