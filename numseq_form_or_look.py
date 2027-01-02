"""Why are heaps not counted: how they are laid out, or how their things look? python numseq_form_or_look.py LEARNER.pt KINDS REPLICATE

Learners of numseq_start.py raised with --own. Things in a line shared a kind and had three parts to their look; things
in a heap shared nothing and had one. So looks alone could tell them apart. Here looks and layout are crossed.
Strangers have looks of the same size as things in a line but share nothing.
Silent: nobody speaks. Begun: the parent says "one two three" in step, and then only leads."""
import random, sys, torch
import row_world as w, hand_world as h, numseq as q, numseq_start as s
from row_model import load_small
torch.set_num_threads(1); m = load_small(sys.argv[1]); k = int(sys.argv[2]); s.own(int(sys.argv[3]))

@torch.no_grad()
def run(look, line, said, N=200):
    R = random.Random('form' + look); E, At = [], []
    for _ in range(N):
        e = w.Episode(R); rest = q.gaps(R, 7); way = q.along(R)
        if look == 'strangers': e.vec.update({i: torch.tensor([a + b + c for a, b, c in zip(h.vec(R), h.vec(R), h.vec(R))]).numpy() for i in range(7)})
        else: q.looks(e, R, 7, None if look == 'heap' else R.choice(s.COUNTED[:k]) if look == 'counted' else R.choice(s.NEW))
        at = [sum(rest[:j]) for j in range(8)]; E.append(q.play(e, 7, rest, way if line else (lambda j: 'jump'), {at[j] + 1: j + 1 for j in range(said)})); At.append(at)
    x = {a: torch.from_numpy(v) for a, v in w.collate(E).items()}; on = x['on']; b = torch.tensor([a[said] for a in At])
    for t in range(1, x['word'].shape[1]):
        p = m({a: v[:, :t] for a, v in x.items()})['word'][:, -1].argmax(-1); x['word'][:, t] = torch.where(on[:, t] & (t > b), p, x['word'][:, t])
    ok = lambda i, j: [(t - At[i][j], int(x['word'][i, t])) for t in range(At[i][j], At[i][j + 1]) if x['word'][i, t]] == [(1, j + 1)]
    return 100 * sum(ok(i, said) for i in range(N)) / N, 100 * sum(all(ok(i, j) for j in range(said, 7)) for i in range(N)) / N
out = []
for look in ('counted', 'new', 'strangers', 'heap'):
    for said in (0, 3): out.append(f"{look} {'begun' if said else 'silent'}: " + ' '.join(f"{'line' if l else 'heap'} {a:.0f}/{b:.0f}" for l in (True, False) for a, b in [run(look, l, said)]))
print(sys.argv[1].split('runs/')[-1], '(next word / on to seven) |', ' | '.join(out))
