"""Can the learner go on counting if it hears itself? python numseq_aloud.py LEARNER.pt ...

The parent leads attention along seven things and counts the first few aloud, then only leads. From then on the
learner speaks: at each moment it says a word if it expects that word more than silence or any other, and hears
what it said. Attention rests for seven moments at the third thing."""
import collections, random, sys, torch
import row_world as w, numseq as q
from row_model import RowLearner

torch.set_num_threads(1)

@torch.no_grad()
def aloud(m, thing, said, N=200, n=7, words=q.SONGS['number']):
    """For each scene, the word said while attention was at each thing (moments after arrival), by the learner."""
    R = random.Random(f'aloud{thing}{said}'); S = [q.meet(R, thing, said, n, words) for _ in range(N)]
    x = {k: torch.from_numpy(v) for k, v in w.collate([e for e, _, _ in S]).items()}; L = x['word'].shape[1]
    begin = torch.tensor([at[said - 1] + 2 if said else 1 for _, at, _ in S]); length = x['on'].sum(1)
    for t in range(1, L):
        p = m({k: v[:, :t] for k, v in x.items()})['word'][:, -1].argmax(-1)
        x['word'][:, t] = torch.where((t >= begin) & (t < length), p, x['word'][:, t])
    out = []
    for i, (e, at, _) in enumerate(S):
        ends = at[1:] + [int(length[i])]
        out.append([[(t - a, int(x['word'][i, t])) for t in range(a, b) if x['word'][i, t]] for a, b in zip(at, ends)])
    return out

def show(x): return str(x) if x <= 12 else 'do re mi fa so la ti'.split()[q.SOLFA.index(x)] if x in q.SOLFA else 'n'

def main(paths):
    for path in paths:
        d = torch.load(path); m = RowLearner(d=64, layers=2, heads=4); m.load_state_dict(d['model']); m.eval(); print(path)
        for thing, song, n in [('hand', 'number', 5), ('blocks', 'number', 7), ('heap', 'number', 7)] + [(t, s, k) for t in ('blocks', 'heap') for s, k in (('number', 10), ('solfa', 7))] * ('songs' in d['kind']):
            for said in (3, 1, 0):
                if song == 'solfa' and not said: continue
                S = q.SONGS[song]; o = aloud(m, thing, said, n=n, words=S); N = len(o)
                right = ['%3.0f' % (100 * sum(s[j] == [(1, S[j])] for s in o) / N) for j in range(said, n)]
                seq = collections.Counter(' '.join('+'.join(show(x) for _, x in s[j]) or '-' for j in range(n)) for s in o)
                print(f'  {n:2} {thing:6} {song:6} parent says {said} | right word, in step, from thing {said + 1}: {" ".join(right):<36} | commonest: ' + '   '.join(f'[{a}] {100 * c / N:.0f}%' for a, c in seq.most_common(2)))

if __name__ == '__main__': main(sys.argv[1:])
