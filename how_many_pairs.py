"""Songs never led: is the last word said again even if the last two words never ended a swept count? python how_many_pairs.py LEARNER.pt SWEPT"""
import random, sys, torch
import row_world as w, numseq as q, how_many as hm
from row_model import load_small
torch.set_num_threads(1); m = load_small(sys.argv[1]); known = {(s[n - 2], s[n - 1]) for s in hm.y.SONGS[:int(sys.argv[2])] for n in range(2, 6)}
R = random.Random('pairs'); E, T = [], []
for _ in range(1000):
    s = R.choice(hm.y.SONGS[50:90]); n = R.choice((3, 4, 5)); e = w.Episode(R); rest = q.gaps(R, n); q.looks(e, R, n, None)
    q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: s[j] for j in range(n)}); e.step(move='none', care=w.CARE_SWEEP); E.append(e); T.append((s, n))
x = {a: torch.from_numpy(v) for a, v in w.collate(E).items()}
with torch.no_grad(): a = m(x)['word'][torch.arange(1000), x['on'].sum(1) - 1].argmax(-1).tolist()
def rate(f): z = [v == s[n - 1] for v, (s, n) in zip(a, T) if f(s, n)]; return f'{100 * sum(z) / max(1, len(z)):.0f} of {len(z)}'
new = lambda s, n: (s[n - 2], s[n - 1]) not in known
print(sys.argv[2], sys.argv[1].split('/')[-1][:9], 'pair known', rate(lambda s, n: not new(s, n)), '| pair new', rate(new), '| pair new, by size', [rate(lambda s, n, k=k: new(s, n) and n == k) for k in (3, 4, 5)])
