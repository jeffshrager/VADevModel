"""Damage: does the count fail as a whole, and apart from the song? python view_damage.py LEARNER.pt LED   (transformers only)

Led songs. 'song': the next word is right when the song is sung alone. On blocks, the parent says three words and the
learner goes on through the seventh: 'word' the right word is said at all while attention is there, 'step' exactly one
word, on arrival, whatever it is, 'count' both. 'whole' and 'part': rows with all four blocks right, or some but not all;
in brackets what 'whole' would be if the four blocks failed independently. Damage is attention heads, or a random
share of the inner units of both layers, silenced."""
import random, sys, torch
import row_world as w, numseq_many as y
from numseq_aloud import aloud
from row_model import load_small
torch.set_num_threads(1); path, k = sys.argv[1], int(sys.argv[2]); m = load_small(path); SG = y.SONGS[:min(k, 20)]; keep = {n: p.clone() for n, p in m.state_dict().items()}; d = 16
R = random.Random('sing'); E = [(s, y.sung(R, s)) for s in SG for _ in range(4)]; X = {a: torch.from_numpy(v) for a, v in w.collate([e for _, e in E]).items()}
def measure():
    with torch.no_grad(): p = m(X)['word']
    song = sum(int(p[i, ps[j] - 1, 1:].argmax()) + 1 == s[j] for i, (s, e) in enumerate(E) for ps in [[t for t, v in enumerate(e.word) if v]] for j in range(3, 7)) / (4 * len(E))
    n = word = step = count = whole = part = 0; col = [0] * 4
    for s in SG:
        for x in aloud(m, 'blocks', 3, N=4, n=7, words=s):
            c = []
            for j in range(3, 7): a = any(v == s[j] for _, v in x[j]); b = len(x[j]) == 1 and x[j][0][0] == 1; word += a; step += b; c.append(a and b); col[j - 3] += a and b
            n += 1; count += sum(c); whole += all(c); part += any(c) and not all(c)
    ind = 1
    for c in col: ind *= c / n
    return [100 * v for v in (song, word / 4 / n, step / 4 / n, count / 4 / n, whole / n, part / n, ind)]
show = lambda v: 'song {:3.0f} | word {:3.0f} step {:3.0f} count {:3.0f} | whole {:3.0f} part {:3.0f} ({:.0f})'.format(*v)
def undo(): m.load_state_dict(keep)
print(path.split('runs/')[-1]); print('  undamaged      ', show(measure()))
for l in range(2):
    for hd in range(4):
        m.tr[l].out.weight.data[:, hd * d:(hd + 1) * d] = 0; print(f'  layer {l + 1} head {hd + 1} ', show(measure())); undo()
G = torch.Generator().manual_seed(1)
for f in (.1, .2, .3, .5):
    V = []
    for _ in range(6):
        for l in range(2): m.tr[l].mlp[2].weight.data[:, torch.rand(256, generator=G) < f] = 0
        V.append(measure()); undo()
    print(f'  {100 * f:.0f}% of units    ', show([sum(c) / 6 for c in zip(*V)]), '| each: ' + ' '.join(f'{v[0]:.0f}/{v[2]:.0f}/{v[3]:.0f}' for v in V))
