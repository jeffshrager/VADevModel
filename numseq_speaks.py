"""What is said of a never-led song when the learner goes on alone? python numseq_speaks.py LEARNER.pt LED SONGS

Only songs whose third-fourth pair is in no led song. At the fourth block: right and in step, right but at another
moment, another word, an ordinary name, or nothing."""
import collections, sys, torch
import row_world as w, numseq_many as y
from numseq_aloud import aloud
from row_model import RowLearner
torch.set_num_threads(1); path, k, known = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
m = RowLearner(d=64, layers=2, heads=4); m.load_state_dict(torch.load(path)['model']); m.eval()
pairs = {(s[i], s[i + 1]) for s in y.SONGS[:k] for i in range(6)}; C = collections.Counter(); n = 0
for s in y.SONGS[k:known]:
    if (s[2], s[3]) in pairs: continue
    for x in aloud(m, 'blocks', 3, N=20, n=7, words=s):
        a = x[3]; n += 1
        C['nothing' if not a else 'right, in step' if a == [(1, s[3])] else 'right, other moment' if [b for _, b in a] == [s[3]] else 'ordinary name' if w.is_name(a[0][1]) else 'other word'] += 1
print(path.split('runs/')[-1], n, '|', ', '.join(f'{a} {100 * C[a] / n:.0f}' for a in ('right, in step', 'right, other moment', 'other word', 'ordinary name', 'nothing')))
