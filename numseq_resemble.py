"""Is starting to count unasked a matter of resemblance? python numseq_resemble.py LEARNER.pt KINDS REPLICATE  (learners raised with --own)

New kinds of line, nothing said. For each row: does the learner say "one" after its first look, and is that look nearer
to a counted kind than to any never-counted kind? Also whether it would say "one" at the first thing if the look there
were the average of the whole kind, without what is particular to the scene and the thing."""
import random, sys, torch
import row_world as w, hand_world as h, numseq as q, numseq_start as s
from row_model import load_small
torch.set_num_threads(1); m = load_small(sys.argv[1]); k = int(sys.argv[2]); s.own(int(sys.argv[3]))
C, U = torch.tensor(s.COUNTED[:k]), torch.tensor(h.SORT)
def starts(E):
    with torch.no_grad(): p = m({a: torch.from_numpy(v) for a, v in w.collate(E).items()})['word'][:, 0]
    return p.argmax(-1) == 1
R = random.Random('resemble'); E = []; B = random.Random('fresh kinds')
for _ in range(1500):
    e = w.Episode(R); q.looks(e, R, 7, h.vec(B)); E.append(q.play(e, 7, q.gaps(R, 7), q.along(R), {}))
x = torch.from_numpy(w.collate(E)['look'])[:, 0].float(); one = starts(E); dc, du = torch.cdist(x, C.float()).min(1)[0], torch.cdist(x, U.float()).min(1)[0]
near = dc < du; f = lambda a: f'{100 * a.float().mean():.0f}'; z = torch.stack([(du - dc), one.float()]); r = torch.corrcoef(z)[0, 1]; Q = (du - dc).argsort().chunk(5)
print(sys.argv[1].split('runs/')[-1], '| starts', f(one), '| look nearer a counted kind', f(near), '| starts if nearer', f(one[near]), 'if not', f(one[~near]), f'| r {r:.2f} | starts by fifths of resemblance:', ' '.join(f(one[i]) for i in Q))
