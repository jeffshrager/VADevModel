"""Chance levels for the never-led songs, and whether learners know those songs as songs. python numseq_chance.py [LEARNER.pt ...]"""
import random, sys, torch
import row_world as w, numseq_many as y
from row_model import RowLearner
torch.set_num_threads(1); n = len(y.POOL); pairs = {(s[i], s[i + 1]) for s in y.SONGS[:50] for i in range(6)}
T = [s for s in y.SONGS[50:90] if (s[2], s[3]) not in pairs]
if len(sys.argv) == 1:
    print('song words', n, '| guess any song word', f'{100 / n:.1f}', '| guess one not yet heard', f'{100 / (n - 3):.1f}')
    for k in (10, 50):
        P = {(s[i], s[i + 1]) for s in y.SONGS[:k] for i in range(6)}
        f = [sum((s[2], v) in P for v in y.POOL if v not in s[:3] and v != s[3]) / (n - 4) for s in T]; print(k, 'led: a wrong word picked at random follows the third word in some led song', f'{100 * sum(f) / len(f):.0f}%')
for path in sys.argv[1:]:
    m = RowLearner(d=64, layers=2, heads=4); m.load_state_dict(torch.load(path)['model']); m.eval(); ok = [0] * 4; c = 0
    for s in T:
        R = random.Random(str(s)); E = [y.sung(R, s) for _ in range(20)]
        with torch.no_grad(): p = m({a: torch.from_numpy(v) for a, v in w.collate(E).items()})['word']
        for i, e in enumerate(E):
            ps = [t for t, v in enumerate(e.word) if v]; c += 1
            for j in range(3, 7): ok[j - 3] += int(p[i, ps[j] - 1, 1:].argmax()) + 1 == s[j]
    print(path, 'sung alone, next word right at 4 5 6 7:', ' '.join(f'{100 * v / c:.0f}' for v in ok))
