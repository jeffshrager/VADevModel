"""Does the learner count under its breath? python how_many_under.py LEARNER.pt

The parent says three words in step with blocks, leads on in silence over five to seven, and sweeps. At the moment of
each silent block's word: which word is likeliest, silence apart? 'place': the word belonging there; 'fourth': the one
after the last heard. Silent: the learner hears nothing. Aloud: it hears the words it says itself. Then the sweep: does it say the
word of the last block, the last word said by anyone, or the third word?"""
import random, sys, torch
import row_world as w, numseq as q, how_many as hm
from row_model import load_small
torch.set_num_threads(1); m = load_small(sys.argv[1]); N = 200
@torch.no_grad()
def run(S, aloud):
    R = random.Random('under'); E, T = [], []
    for _ in range(N):
        s = R.choice(S); n = R.choice((5, 6, 7)); e = w.Episode(R); rest = q.gaps(R, n); q.looks(e, R, n, None); at = [sum(rest[:j]) for j in range(n + 1)]
        q.play(e, n, rest, q.along(R), {at[j] + 1: s[j] for j in range(3)}); e.step(move='none', care=w.CARE_SWEEP); E.append(e); T.append((s, n, at))
    x = {a: torch.from_numpy(v) for a, v in w.collate(E).items()}; L = x['on'].sum(1)
    if aloud:
        b = torch.tensor([t[2][3] for t in T])
        for t in range(1, x['word'].shape[1]):
            p = m({a: v[:, :t] for a, v in x.items()})['word'][:, -1].argmax(-1); x['word'][:, t] = torch.where((t < L - 1) & (t > b), p, x['word'][:, t])
    p = m(x)['word'].softmax(-1); out = []
    for j in (3, 4, 5, 6):
        z = [(p[i, at[j]], s) for i, (s, n, at) in enumerate(T) if n > j]; g = [int(v[1:].argmax()) + 1 for v, _ in z]; f = lambda c: 100 * sum(c) / len(z)
        out.append(f"block {j + 1}: place {f([a == s[j] for a, (_, s) in zip(g, z)]):.0f} fourth {f([a == s[3] for a, (_, s) in zip(g, z)]):.0f} (any word {100 * sum(1 - float(v[0]) for v, _ in z) / len(z):.0f})")
    e = p[torch.arange(N), L - 1]; a = e.argmax(-1).tolist(); last = [next(int(v) for v in x['word'][i, :L[i]].flip(0) if v) for i in range(N)]; f = lambda c: 100 * sum(c) / N
    out.append(f"SWEEP: last block's {f([v == s[n - 1] for v, (s, n, _) in zip(a, T)]):.0f}, last said {f([v == u for v, u in zip(a, last)]):.0f}, third {f([v == s[2] for v, (s, _, _) in zip(a, T)]):.0f}, last said was right {f([u == s[n - 1] for u, (s, n, _) in zip(last, T)]):.0f}")
    return ' | '.join(out)
for name, S in (('led', hm.y.SONGS[:50]), ('never led', hm.y.SONGS[50:90])):
    for al in (False, True): print(sys.argv[1].split('runs/')[-1][:20], name, 'ALOUD' if al else 'SILENT', run(S, al), flush=True)
