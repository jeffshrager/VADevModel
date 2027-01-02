"""Breaking the count: what does a learner expect after the parent does something odd? python view_break.py LEARNER.pt LED [LED_SONGS_TESTED]

The parent leads along seven blocks saying a led song w1..w7 in step, with something odd at the fourth:
  none     w4 is said           skip    nothing is said            again   w3 is said again
  ahead    w5 is said           strange a word not in the song     two     w4 and then w5 while attention rests
From the fifth block on the learner speaks and hears itself. Each row is then classed by all it says at blocks 5 to 7:
  by word  goes on from the last song word heard     by place  says the word that belongs at that block
  mended   goes back for the word that was passed over, and then on (w4 w6 w7 after "ahead")
  other    a run of some other led song              mixed     one word to a block, but no run       loose   not one word to a block"""
import collections, random, sys, torch
import row_world as w, numseq as q, numseq_many as y
from row_model import load_small
torch.set_num_threads(1); KINDS = ('none', 'skip', 'again', 'ahead', 'strange', 'two')

def parts(R, s, kind):
    e = w.Episode(R); rest = q.gaps(R, 7); rest[3] = 4; q.looks(e, R, 7, None)
    at = [sum(rest[:j]) for j in range(8)]; odd = R.choice([v for v in y.POOL if v not in s])
    words = {at[j] + 1: s[j] for j in range(3)}; x = dict(none=s[3], again=s[2], ahead=s[4], strange=odd, two=s[3]).get(kind)
    if x: words[at[3] + 1] = x
    if kind == 'two': words[at[3] + 2] = s[4]
    return q.play(e, 7, rest, q.along(R), words), at, odd

@torch.no_grad()
def run(m, songs, kind, N):
    R = random.Random('break' + kind); S = [(s, *parts(R, s, kind)) for s in songs for _ in range(N)]
    x = {k: torch.from_numpy(v) for k, v in w.collate([e for _, e, _, _ in S]).items()}; begin = torch.tensor([at[4] for *_, at, _ in S]); L = x['word'].shape[1]; on = x['on']
    for t in range(1, L):
        p = m({k: v[:, :t] for k, v in x.items()})['word'][:, -1].argmax(-1); x['word'][:, t] = torch.where((t >= begin) & on[:, t], p, x['word'][:, t])
    return S, x['word']

def classify(s, last, said, led):
    """said: three lists of (moments after arrival, word). last: index in the song of the last word heard."""
    if any(len(z) != 1 or z[0][0] != 1 for z in said): return 'loose'
    v = [z[0][1] for z in said]; run = lambda g, i: [g[i + k] if i + k < len(g) else None for k in range(3)]
    ok = lambda want: any(a is not None for a in want) and all(a is None or a == b for a, b in zip(want, v))
    a, b = ok(run(s, last + 1)) if last is not None else False, ok(run(s, 4))
    if a and b: return 'both'
    if a: return 'by word'
    if b: return 'by place'
    if last == 4 and v == [s[3], s[5], s[6]]: return 'mended'
    for g in led:
        if g is not s and any(g[i:i + 3] == v for i in range(5)): return 'other'
    return 'mixed'

if __name__ == '__main__':
    path, k = sys.argv[1], int(sys.argv[2]); m = load_small(path); led = y.SONGS[:k]; print(path.split('runs/')[-1])
    for kind in KINDS:
        S, W = run(m, led[:40], kind, 5); C = collections.Counter(); ex = collections.Counter()
        last = dict(none=3, skip=2, again=2, ahead=4, strange=2, two=4)[kind]
        for i, (s, e, at, odd) in enumerate(S):
            n = at[7]; said = [[(t - a, int(W[i, t])) for t in range(a, b) if W[i, t]] for a, b in zip(at[4:7], at[5:8])]
            c = classify(s, last, said, led); C[c] += 1; ex[' '.join(('w%d' % (s.index(z[0][1]) + 1) if z and z[0][1] in s else 'x' if z else '-') + ('+' * (len(z) > 1)) for z in said)] += 1
        print(f'  {kind:8}', ' '.join(f'{c} {100 * C[c] / len(S):3.0f} ' for c in ('both', 'by word', 'by place', 'mended', 'other', 'mixed', 'loose')), '| commonest', '; '.join(f'{a} {100 * b / len(S):.0f}' for a, b in ex.most_common(3)))
