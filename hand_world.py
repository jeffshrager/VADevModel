"""Hand world: does anything ring? A small network grows up with a hand and then meets a line of blocks.

  python hand_world.py KIND REPLICATE STEPS        KIND: see KINDS

A touch takes two moments: the learner moves to a thing and sees or feels it in silence; then, still there, it
may hear the thing's name. So what it expects to hear is read off after the touch, before anything is said.

The hand has five fingers, named one to five from the thumb. They share the look of skin, and each finger has a
little of its own. It is gone along from either end, and back and forth, leftward or rightward from the thumb
(two hands). 'varied': the look changes from scene to scene, and a quarter of the time the hand is felt and not
seen. 'same': it always looks the same. 'shuffled': varied, but the names fall on the fingers in a new order in
each scene. In the next kinds a finger cannot be told by its look, and the hand is always seen. 'plain': all
fingers of a hand look alike. 'dressed': each finger looks different in every scene, as if in odd gloves.
'dressed-shuffled': the same, with shuffled names. Half of all scenes are of other things, never in a line, each called by some name or by none. No
line of anything but fingers is ever met, except in the last kinds, which are 'dressed' with three scenes in ten
(taken from hands and heaps alike) being lines of other things, gone along in the same way, of three to nine
members, called by other names or by none, never by numbers. 'fence': always the same sort of thing.
'lines': one of eight sorts. 'lines-shuffled': the same, with shuffled names on the fingers. Exploratory."""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w
from row_model import RowLearner, loss_fn

KINDS = ('varied', 'same', 'shuffled', 'plain', 'dressed', 'dressed-shuffled',
         'fence', 'lines', 'lines-shuffled')
B = random.Random('the body'); vec = lambda R, s=1.: [s * R.gauss(0, 1) for _ in range(w.D)]
SKIN, FINGER = vec(B), [vec(B, .5) for _ in range(5)]
SORT = [vec(B) for _ in range(8)]                     # the look of a fence, a string of beads, and so on

def touch(e, obj, move, word=w.SIL, felt=False):
    """Go to a thing, then perhaps hear its name."""
    for mv, wd in ((move, w.SIL), ('none', word)):
        e.step(None if felt else obj, mv, wd, w.CARE_ZERO if wd else w.CARE_NONE)

def hand(R, kind):
    e = w.Episode(R); out = R.choice(('left', 'right')); back = 'left' if out == 'right' else 'right'
    felt = kind in ('varied', 'shuffled') and R.random() < .25; extra = [0.] * w.D if kind == 'same' else vec(R)
    for i in range(5): e.vec[i] = torch.tensor([a + b + c for a, b, c in zip(SKIN, FINGER[i], extra)]).numpy()
    odd = kind != 'plain' and kind not in KINDS[:3]                            # fingers in odd gloves
    if kind == 'plain' or odd:
        for i in range(5): e.vec[i] = torch.tensor([a + b + c for a, b, c in zip(SKIN, extra, vec(R) if odd else [0.] * w.D)]).numpy()
    name = R.sample(range(1, 6), 5) if 'shuffled' in kind else [1, 2, 3, 4, 5]
    spoken = 0 if R.random() < .3 else .8                                      # some hands are met in silence
    u = R.random(); i = 0 if u < .6 else 4 if u < .8 else R.randrange(5); d = 1 if i == 0 else -1; move = 'jump'
    for _ in range(R.randrange(5, 10)):
        touch(e, i, move, name[i] if R.random() < spoken else w.SIL, felt)
        if not 0 <= i + d < 5 or R.random() < .12: d = -d
        if not 0 <= i + d < 5: d = -d
        i += d; move = out if d > 0 else back
    return e

def others(R):
    e = w.Episode(R); n = R.randrange(1, 6); names = w.names_for(R, n); spoken = 0 if R.random() < .3 else .8
    for j in range(R.randrange(5, 10)):
        k = j if j < n else R.randrange(n)
        touch(e, k, R.choice(('jump', 'follow')), names[k] if R.random() < spoken else w.SIL)
    return e

def line(R, kind):
    e = w.Episode(R); n = R.randrange(3, 10); names = w.names_for(R, n); spoken = 0 if R.random() < .3 else .8
    sort = SORT[0 if kind == 'fence' else R.randrange(8)]; extra = vec(R); out = R.choice(('left', 'right')); back = 'left' if out == 'right' else 'right'
    for i in range(n): e.vec[i] = torch.tensor([a + b + c for a, b, c in zip(sort, extra, vec(R))]).numpy()
    i, d, move = 0, 1, 'jump'
    for _ in range(R.randrange(5, 10)):
        touch(e, i, move, names[i] if R.random() < spoken else w.SIL)
        if not 0 <= i + d < n or R.random() < .12: d = -d
        if not 0 <= i + d < n: d = -d
        i += d; move = out if d > 0 else back
    return e

def scene(R, kind):
    if ('fence' in kind or 'lines' in kind) and R.random() < .3: return line(R, kind)
    return hand(R, kind) if R.random() < .5 else others(R)

# ---- tests: what number is expected after each touch, with nothing named (or only the first thing)

THINGS = ('hand', 'skin in a line', 'blocks in a line', 'skin in a heap', 'blocks in a heap', 'blocks felt in a line', 'fence in a line', 'half skin in a line')
def meet(R, thing, path, named):
    e = w.Episode(R); right = R.random() < .5; extra = vec(R)
    for i in set(path):
        v = vec(R)
        if 'fence' in thing: v = [a + b + c for a, b, c in zip(SORT[0], extra, v)]
        if 'half' in thing: v = [.5 * a + b + c for a, b, c in zip(SKIN, extra, v)]
        elif 'skin' in thing: v = [a + b + .5 * c for a, b, c in zip(SKIN, extra, v)]
        if thing == 'hand': v = [a + b + c for a, b, c in zip(SKIN, FINGER[min(i, 4)], extra)]
        e.vec[i] = torch.tensor(v).numpy()
    for j, i in enumerate(path):
        step = 'jump' if j == 0 or 'heap' in thing else 'right' if (i > path[j - 1]) == right else 'left'
        touch(e, i, step, 1 if named and j == 0 else w.SIL, 'felt' in thing)
    return e

@torch.no_grad()
def listen(m, thing, path, named, N=300):
    """For each touch: weight on all number words, and how it is shared among one to five."""
    R = random.Random(f'{thing}{path}'); x = {k: torch.from_numpy(v) for k, v in w.collate([meet(R, thing, path, named) for _ in range(N)]).items()}
    p = m(x)['word'].softmax(-1)[:, 0:2 * len(path):2, 1:w.NNUM + 1]; total = p.sum(-1)
    return total.mean(0).tolist(), (p / total[..., None]).mean(0)[:, :5].tolist()

def main(kind, rep, steps, out, every=500):
    torch.set_num_threads(1); torch.manual_seed(rep); R = random.Random(f'{rep}-{kind}-hand')
    m = RowLearner(d=64, layers=2, heads=4); opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01); t0 = last = time.time()
    for s in range(1, steps + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * max(.05, 1 - s / steps)
        x = {k: torch.from_numpy(v) for k, v in w.collate([scene(R, kind) for _ in range(64)]).items()}
        loss = loss_fn(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {kind} {rep} step {s} loss {loss.item():.3f}', flush=True)
        if s % every == 0:
            t, q = listen(m, 'hand', (0, 1, 2, 3, 4), False, 100); print(kind, rep, s, f'{time.time() - t0:.0f}s loss {loss.item():.3f} silent hand, right name:', *(f'{100 * q[i][i]:.0f}' for i in range(5)), flush=True)
    m.eval(); res = {}
    for thing in THINGS:
        for path in ((0, 1, 2, 3, 4, 5, 6), (0, 1, 2, 3, 2, 1)):
            if thing == 'hand' and max(path) > 4: path = path[:5]
            for named in (False, True): res[f'{thing}|{"".join(str(i + 1) for i in path)}|{"first named" if named else "silent"}'] = listen(m, thing, path, named)
    f = f'{out}/hand_{kind}_r{rep}'; json.dump(dict(kind=kind, rep=rep, steps=steps, res=res), open(f + '.json', 'w'), indent=1)
    torch.save(dict(model=m.state_dict(), kind=kind, rep=rep, steps=steps), f + '.pt')

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('kind', choices=KINDS); a.add_argument('rep', type=int); a.add_argument('steps', type=int)
    a.add_argument('--out', default='runs/hand1'); a = a.parse_args(); os.makedirs(a.out, exist_ok=True); main(a.kind, a.rep, a.steps, a.out)
