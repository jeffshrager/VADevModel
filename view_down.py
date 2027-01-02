"""Coloring downward: does merely hearing a song bring on the being led, if the song has been led? python view_down.py LEARNER.pt LED KNOWN

Songs are sung with nothing attended to, as in all singing. Led songs and never-led songs differ only in having been
led along fingers. At the moment before each word, and the moment after it: how strongly is attention expected to move
(log odds), and how far does the look expected lean towards skin (1 = as much as when a hand is attended to)?
And the other way: attention led in silence along new things: how strongly is a song word expected on arrival and at rest?"""
import random, sys, torch
import row_world as w, hand_world as h, numseq as q, numseq_many as y
from row_model import load_small
torch.set_num_threads(1); path, k, known = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); m = load_small(path)
SK = torch.tensor(h.SKIN); SK = SK / SK.norm(); MV = [w.M['left'], w.M['right'], w.M['jump']]
def pred(E):
    x = {a: torch.from_numpy(v) for a, v in w.collate(E).items()}
    with torch.no_grad(): return m(x), x
R = random.Random('full'); E = [q.play(e, 7, q.gaps(R, 7), q.along(R), {}) for _ in range(200) for e in [w.Episode(R)] if q.looks(e, R, 7, h.SKIN) is None]
p, x = pred(E); full = float((p['look'] @ SK)[x['on']].mean())
def sing(s, N=20):
    R = random.Random(str(len(s)) + 'sing'); E = [y.sung(R, s) for _ in range(N)]; p, x = pred(E); pr = p['move'].softmax(-1)[..., MV].sum(-1); lo = torch.log(pr / (1 - pr)); L = p['look'] @ SK / full; a = [[], []]; b = [[], []]
    for i, e in enumerate(E):
        ws = [t for t, v in enumerate(e.word) if v]
        for t in ws[2:5]:
            a[0].append(float(lo[i, t - 1])); a[1].append(float(lo[i, t])); b[0].append(float(L[i, t - 1])); b[1].append(float(L[i, t]))
    return [sum(v) / len(v) for v in a + b]
mean = lambda V: [sum(c) / len(V) for c in zip(*V)]
A, B = [sing(s) for s in y.SONGS[:min(k, 40)]], [sing(s) for s in y.SONGS[k:known][:40]]
sd = lambda V, j: (sum((v[j] - mean(V)[j]) ** 2 for v in V) / (len(V) - 1)) ** .5
out = []
for j, n in enumerate(('move, before word', 'move, after word', 'skin, before', 'skin, after')):
    a, b = mean(A)[j], mean(B)[j]; se = (sd(A, j) ** 2 / len(A) + sd(B, j) ** 2 / len(B)) ** .5; out.append(f'{n}: led {a:.2f} unmet {b:.2f} (diff/se {(a - b) / se:+.1f})')
R = random.Random('silent'); E, At = [], []
for _ in range(300):
    e = w.Episode(R); rest = q.gaps(R, 7); q.looks(e, R, 7, h.vec(R)); E.append(q.play(e, 7, rest, q.along(R), {})); At.append([sum(rest[:j]) for j in range(7)])
p, x = pred(E); P = p['word'].softmax(-1); sw = P[..., y.POOL].sum(-1)
arr = sum(float(sw[i, t]) for i, a in enumerate(At) for t in a[1:]) / 1800; rst = sum(float(sw[i, t + 1]) for i, a in enumerate(At) for t in a[1:]) / 1800
print(path.split('runs/')[-1], '|', ' | '.join(out), f'| silent leading, song word expected: on arrival {100 * arr:.1f}, at rest {100 * rst:.1f}')
