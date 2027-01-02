"""Two views side by side: the enumerable view and starting over. python two_views.py GROUP REPLICATE

A new stream carries happenings: twelve kinds, such as a clap or a stomp, which are not words.
  enumerable     led along two to seven fingers with one of fifty songs in step (ninety songs are also heard alone)
  starting over  two to four happenings in order, a pause, and the same again from the start, two to four times through.
                 Nothing is attended to and nothing is said. Which happenings, and how many, are new each time
GROUP = both, enum, over or neither. A group without a view gets the same things without what makes the view: fingers led
along with names out of step; happenings with the same pauses that never start over. All have the same amount of everything.
--wide count: in half of the scenes of being led along, claps, jumps and the like are counted instead, with nothing attended
to. --wide seen: the same deeds, with names out of step. Whole runs of happenings are never counted in either.
Tests. Enumerable: as numseq_many.py, next words aloud along seven blocks. Starting over: the second time through, which
happening is likeliest next, at the start and after it; for three, four and, never met, five happenings."""
import argparse, json, os, random, time
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
import row_world as w, hand_world as h, numseq as q, numseq_many as y
from row_model import RowLearner, loss_fn

NA = 13; y.KNOWN, y.UPTO, y.STOPS, y.LOOSE = 90, 7, 0, True; WIDE = ''
class TwoLearner(RowLearner):
    def __init__(s, d=64, layers=2, heads=4):
        super().__init__(d, layers, heads); s.act = nn.Embedding(NA, d); s.head['act'] = nn.Linear(d, NA)
    def forward(s, x):
        a = x.get('act'); a = torch.zeros_like(x['word']) if a is None else a; z = s.pos[:a.shape[1]] + s.look(x['look']) + s.act(a) + sum(e(x[k]) for k, e in s.emb.items())
        z = s.norm(s.tr(z)); return {k: f(z) for k, f in s.head.items()}
def collate(E):
    x = w.collate(E); x['act'] = np.zeros_like(x['word'])
    for b, e in enumerate(E):
        if hasattr(e, 'act'): x['act'][b, :len(e.act)] = e.act
    return {k: torch.from_numpy(v) for k, v in x.items()}
def loss_two(o, x): on = x['on'][:, 1:]; return loss_fn(o, x) + F.cross_entropy(o['act'][:, :-1][on], x['act'][:, 1:][on])

def happen(R, k, laps, over=True):
    """k happenings, a pause, and again. Gives also the moment of each happening."""
    e = w.Episode(R); e.act = []; at = []; run = R.sample(range(1, NA), k)
    for l in range(laps):
        if l and not over: run = R.sample(range(1, NA), k)
        for j in range(k):
            if len(e.act) > 43: return e, at
            for a in [0] * (R.randint(1, 2) + (2 if l and j == 0 else 0)): e.step(); e.act.append(a)
            at.append(len(e.act)); e.step(); e.act.append(run[j])
    return e, at
def apart(R):
    e = w.Episode(R); n = R.randint(2, 7); rest = q.gaps(R, n); q.looks(e, R, n, h.SKIN); names = w.names_for(R, n)
    return q.play(e, n, rest, q.along(R), dict(zip(sorted(R.sample(range(1, sum(rest) + 1), n)), names)))
DEEDS = ('event', 'remove', 'follow', 'other-row', 'far-left', 'far-right', 'moved')   # movements never used with things here
def deeds(R, count):
    """Two to seven claps, jumps or the like, nothing attended to: one deed over and over, or a new one each time."""
    e = w.Episode(R); e.act = []; n = R.randint(2, 7); rest = q.gaps(R, n); song = R.choice(y.SONGS[:50]); names = w.names_for(R, n); own = R.random() < .5; same = R.random() < .5
    pick = (lambda: R.choice(DEEDS)) if own else (lambda: R.randrange(1, NA)); d = pick(); at = [sum(rest[:j]) for j in range(n)]
    words = {t + 1: song[j] for j, t in enumerate(at)} if count else dict(zip(sorted(R.sample(range(1, sum(rest) + 1), n)), names))
    for t in range(sum(rest) + 1):
        hit = t in at; d = d if same or not hit else pick(); e.step(move=d if hit and own else 'none', word=words.get(t, w.SIL)); e.act.append(d if hit and not own else 0)
    return e
def scene(R, enum, over):
    u = R.random()
    if WIDE and .25 <= u < .55 and R.random() < .5: return deeds(R, enum and WIDE == 'count')
    if u < .25: return y.sung(R, R.choice(y.SONGS[:90]))
    if u < .55: return y.led(R, R.choice(y.SONGS[:50])) if enum else apart(R)
    return y.loose(R) if u < .7 else happen(R, R.randint(2, 4), R.randint(2, 4), over)[0]

@torch.no_grad()
def exam(m, N=200):
    m.eval(); r = {}; R = random.Random('two views')
    for k in (3, 4, 5):
        S = [happen(R, k, 2) for _ in range(N)]; x = collate([e for e, _ in S]); p = m(x)['act']; c = [[], []]
        for i, (_, at) in enumerate(S):
            for j in range(k): c[j > 0].append(int(p[i, at[k + j] - 1, 1:].argmax()) + 1 == int(x['act'][i, at[k + j]]))
        r[f'over {k}'] = [sum(v) / len(v) for v in c]
    r.update({a: v for a, v in y.exam(m, 50).items() if 'blocks' in a}); m.eval(); m.train(); return r
def show(r): return ' | '.join(f"{k}: " + ' '.join(f'{100 * v:.0f}' for v in a) for k, a in r.items())

def main(a):
    torch.set_num_threads(1); torch.manual_seed(a.rep); R = random.Random(f'{a.rep}-{a.group}-two'); t0 = last = time.time(); hist = []; enum, over = a.group in ('both', 'enum'), a.group in ('both', 'over')
    m = TwoLearner(); opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(1, a.steps + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * min(1, max(.05, (a.steps - s) / 1500))
        x = collate([scene(R, enum, over) for _ in range(64)]); loss = loss_two(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {a.group} {a.rep} step {s} loss {loss.item():.3f}', flush=True)
        if s % 1500 == 0 or s == a.steps: hist.append(dict(step=s, **exam(m))); print(a.group, a.rep, s, f'{time.time() - t0:.0f}s', show({k: v for k, v in hist[-1].items() if k != 'step'}), flush=True)
    f = f'{a.out}/{a.group}_r{a.rep}'; json.dump(dict(group=a.group, rep=a.rep, hist=hist), open(f + '.json', 'w'), indent=1); torch.save(dict(model=m.state_dict()), f + '.pt')

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('group', choices=('both', 'enum', 'over', 'neither')); p.add_argument('rep', type=int); p.add_argument('--steps', type=int, default=9000); p.add_argument('--out', default='runs/two1'); p.add_argument('--wide', default='', choices=('', 'count', 'seen'))
    a = p.parse_args(); WIDE = a.wide; os.makedirs(a.out, exist_ok=True); main(a)
