"""Is carrying over explained by words or pairs of words met on fingers in other songs? python numseq_overlap.py LEARNER.pt LED SONGS

Never-led songs: the word under the silence at the fourth thing, for songs whose third-fourth pair is in no led song,
split by whether the fourth word was itself ever met on a finger. Led songs: the sixth word said aloud in step, split
by whether the fifth-sixth pair was met on fingers in another led song, and if not, whether the sixth word was."""
import random, sys, torch
import row_world as w, numseq as q, numseq_many as y
from numseq_aloud import aloud
from row_model import RowLearner

torch.set_num_threads(1); path, k, known = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
m = RowLearner(d=64, layers=2, heads=4); m.load_state_dict(torch.load(path)['model']); m.eval()
L = y.SONGS[:k]; words = {a for s in L for a in s[:5]}; pairs = {(s[i], s[i + 1]) for s in L for i in range(6)}; onfing = {(s[i], s[i + 1]) for s in L for i in range(4)}
A, B = {}, {}
for s in y.SONGS[k:known]:
    R = random.Random(str(s)); S = [q.meet(R, 'blocks', 3, 7, s) for _ in range(20)]
    with torch.no_grad(): p = m({a: torch.from_numpy(v) for a, v in w.collate([e for e, _, _ in S]).items()})['word']
    c = sum(int(p[i, at[3], 1:].argmax()) + 1 == s[3] for i, (_, at, _) in enumerate(S)) / 20
    A.setdefault('pair in a led song' if (s[2], s[3]) in pairs else 'new pair, word met on fingers' if s[3] in words else 'new pair, word never on fingers', []).append(c)
for s in L:
    o = aloud(m, 'blocks', 3, N=12, n=7, words=s); c = sum(x[5] == [(1, s[5])] for x in o) / 12
    B.setdefault('pair on fingers elsewhere' if (s[4], s[5]) in onfing else 'new pair, word on fingers elsewhere' if s[5] in words else 'word never on fingers', []).append(c)
print(path.split('/')[-1]); [print('   ', n, '|', ' | '.join(f'{a} ({len(v)}): {100 * sum(v) / len(v):.0f}' for a, v in sorted(D.items()))) for n, D in (('never led, 4th, under the silence', A), ('led, 6th, aloud', B))]
