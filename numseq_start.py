"""What makes a learner start to count with nobody starting it? python numseq_start.py KINDS REPLICATE

As numseq_many.py with ninety songs, fifty of them led, along two to seven things, the parent never falling silent
partway and ordinary names out of step. Two changes. Half of the led scenes use the count, "one" to "seven". And led
scenes are about KINDS kinds of things (1: only fingers; 4; 16), with the same number of led scenes in all. Eight other
kinds of line, and heaps, are never counted: they are led along in silence, or with ordinary names at any moments.
Test: attention is led along seven things and the parent says nothing at all. Things are of a counted kind, of a
never-counted kind, of a kind never seen before, or a heap. The learner speaks."""
import argparse, collections, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q, numseq_many as y
from row_model import RowLearner, loss_fn

B = random.Random('counted kinds'); COUNTED = [h.SKIN] + [h.vec(B) for _ in range(15)]; NEW = [h.vec(B) for _ in range(20)]
OWN = ''; HEAPS = True; COUNT = list(range(1, 8)); y.KNOWN = 90

def own(rep):
    """Give this learner kinds of things of its own, counted, never counted and new, instead of those all learners share."""
    global COUNTED, NEW, OWN; OWN = rep
    O = random.Random(f'own{rep}'); COUNTED = [h.SKIN] + [h.vec(O) for _ in range(15)]; NEW = [h.vec(O) for _ in range(20)]; h.SORT[:] = [h.vec(O) for _ in range(8)]
def led(R, kinds):
    s = COUNT if R.random() < .5 else R.choice(y.SONGS[:50]); e = w.Episode(R); n = R.randint(2, 7); rest = q.gaps(R, n); q.looks(e, R, n, R.choice(COUNTED[:kinds]))
    return q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: s[j] for j in range(n)})
def lines(R):
    """As y.loose, but never a heap."""
    e = w.Episode(R); n = R.randrange(3, 8); rest = q.gaps(R, n); q.looks(e, R, n, R.choice(h.SORT)); names = w.names_for(R, n)
    return q.play(e, n, rest, q.along(R), {} if R.random() < .5 else dict(zip(sorted(R.sample(range(1, sum(rest) + 1), n)), names)))
def scene(R, kinds):
    u = R.random()
    if u < .35: return y.sung(R, COUNT if R.random() < .2 else R.choice(y.SONGS[:90]))
    return led(R, kinds) if u < .7 else y.loose(R) if HEAPS else lines(R)

@torch.no_grad()
def alone(m, thing, kinds, N=200):
    """What the learner says, with attention led along seven things in silence."""
    R = random.Random('alone' + thing + str(OWN)); S = []
    for _ in range(N):
        e = w.Episode(R); rest = q.gaps(R, 7); q.looks(e, R, 7, None if thing == 'heap' else R.choice(dict(counted=COUNTED[:kinds], uncounted=h.SORT, new=NEW)[thing]))
        S.append((q.play(e, 7, rest, (lambda j: 'jump') if thing == 'heap' else q.along(R), {}), [sum(rest[:j]) for j in range(8)]))
    x = {k: torch.from_numpy(v) for k, v in w.collate([e for e, _ in S]).items()}; first = None; on = x['on']
    for t in range(1, x['word'].shape[1]):
        p = m({k: v[:, :t] for k, v in x.items()})['word'][:, -1]
        if first is None: first = float(p.softmax(-1)[:, 1].mean())
        x['word'][:, t] = torch.where(on[:, t], p.argmax(-1), x['word'][:, t])
    C = collections.Counter(); seq = collections.Counter()
    for i, (_, at) in enumerate(S):
        said = [[(t - a, int(x['word'][i, t])) for t in range(a, b) if x['word'][i, t]] for a, b in zip(at, at[1:])]
        one = lambda j: said[j] == [(1, j + 1)]; seq[' '.join('+'.join(str(v) if v < 13 else 'n' if w.is_name(v) else 's' for _, v in z) or '-' for z in said)] += 1
        C['one'] += one(0); C['to three'] += all(map(one, range(3))); C['to seven'] += all(map(one, range(7))); C['form'] += all(len(z) == 1 and z[0][0] == 1 for z in said); C['nothing'] += not any(said)
        C['starts later'] += not said[0] and any(said)
    return dict(weight_on_one=first, **{k: C[k] / N for k in ('one', 'to three', 'to seven', 'form', 'starts later', 'nothing')}, commonest=seq.most_common(3))

def exam(m, kinds, N=200):
    m.eval(); r = {t: alone(m, t, kinds, N) for t in ('counted', 'uncounted', 'new', 'heap')}; m.train(); return r
def show(r): return ' | '.join(f"{t}: one {100 * v['one']:.0f} (weight {100 * v['weight_on_one']:.0f}), to seven {100 * v['to seven']:.0f}, silent {100 * v['nothing']:.0f}" for t, v in r.items())

def main(kinds, rep, out, steps):
    torch.set_num_threads(1); torch.manual_seed(rep); R = random.Random(f'{rep}-{kinds}-start'); t0 = last = time.time(); hist = []
    m = RowLearner(d=64, layers=2, heads=4); opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(1, steps + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * min(1, max(.05, (steps - s) / 1500))
        x = {a: torch.from_numpy(v) for a, v in w.collate([scene(R, kinds) for _ in range(64)]).items()}
        loss = loss_fn(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {kinds} kinds {rep} step {s} loss {loss.item():.3f}', flush=True)
        if s % 1000 == 0 or s == steps: hist.append(dict(step=s, **exam(m, kinds))); print(kinds, 'kinds, learner', rep, s, f'{time.time() - t0:.0f}s', show({k: v for k, v in hist[-1].items() if k != 'step'}), flush=True)
    f = f'{out}/start_{kinds}_r{rep}'; json.dump(dict(kinds=kinds, rep=rep, hist=hist), open(f + '.json', 'w'), indent=1); torch.save(dict(model=m.state_dict(), kind=f'start{kinds}', rep=rep), f + '.pt')

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('kinds', type=int); a.add_argument('rep', type=int); a.add_argument('--out', default='runs/start1'); a.add_argument('--steps', type=int, default=9000)
    a.add_argument('--own', action='store_true'); a.add_argument('--noheaps', action='store_true'); a = a.parse_args(); own(a.rep) if a.own else None; HEAPS = not a.noheaps; os.makedirs(a.out, exist_ok=True); main(a.kinds, a.rep, a.out, a.steps)
