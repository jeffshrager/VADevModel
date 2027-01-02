"""After a count and a sweep, where in the song does the word said come from? python how_many_errors.py LEARNER.pt"""
import collections, random, sys, torch
import row_world as w, numseq as q, how_many as hm
from row_model import load_small
torch.set_num_threads(1); m = load_small(sys.argv[1]); out = []
with torch.no_grad():
    for name, S in hm.SET.items():
        R = random.Random('err'); E, T = [], []
        for _ in range(400):
            s = R.choice(S); n = R.choice((3, 4, 5)); e = w.Episode(R); rest = q.gaps(R, n); q.looks(e, R, n, None)
            q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: s[j] for j in range(n)}); e.step(move='none', care=w.CARE_SWEEP); E.append(e); T.append((s, n))
        x = {a: torch.from_numpy(v) for a, v in w.collate(E).items()}; a = m(x)['word'][torch.arange(400), x['on'].sum(1) - 1].argmax(-1).tolist()
        c = collections.Counter('silent' if v == 0 else 'last' if v == s[n - 1] else 'heard earlier' if v in s[:n - 1] else 'later in song' if v in s else 'not in song' for v, (s, n) in zip(a, T))
        out.append(name + ': ' + ', '.join(f'{k} {c[k] / 4:.0f}' for k in ('last', 'heard earlier', 'later in song', 'not in song', 'silent')))
print(sys.argv[1].split('/')[-1], '|', ' | '.join(out))
