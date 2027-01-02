"""Duck-rabbit, closer. python duck_second.py REPLICATE -> one line of json
second  rows whose look is between the two grounds, words drawn by chance: a learner that has gone back and said one two three
        again must choose once more between one and four. Does it hold to the way it took? Beside it, the first choice at the same look
flip    the very same rows with only the first thing changed: how many go on under one cue and back under the other
unled   songs never led: chance given at the fourth thing to word four and word one, on each ground; and how often it is silent"""
import json, random, sys, torch, row_world as w, duck_rabbit as d
torch.set_num_threads(1); r = int(sys.argv[1]); m = d.RowLearner(d=64, layers=2, heads=4); m.load_state_dict(torch.load(f'runs/duck1/duck_r{r}.pt')['model']); m.eval(); out = dict(rep=r)
@torch.no_grad()
def run(songs, test, cue, N, draw):
    G = torch.Generator().manual_seed(7); S = [(songs[i % len(songs)], *d.case(random.Random(f'second{i}'), songs[i % len(songs)], test, cue)) for i in range(N)]
    x = {k: torch.from_numpy(v) for k, v in w.collate([e for _, e, _ in S]).items()}; begin = torch.tensor([a[2] + 2 for *_, a in S]); end = x['on'].sum(1); p4 = []
    P = torch.zeros(N, x['word'].shape[1], w.NW)
    for t in range(int(begin.min()), x['word'].shape[1]):
        p = m({k: v[:, :t] for k, v in x.items()})['word'][:, -1].softmax(-1); P[:, t] = p; c = torch.multinomial(p, 1, generator=G)[:, 0] if draw else p.argmax(-1); x['word'][:, t] = torch.where((t >= begin) & (t < end), c, x['word'][:, t])
    said = [[[(t - a[j], int(x['word'][i, t])) for t in range(a[j], a[j + 1]) if x['word'][i, t]] for j in range(3, 7)] for i, (_, _, a) in enumerate(S)]
    return S, said, P
for c in (.375, .5, .625):
    S, said, P = run(d.LED, 'morph', c, 600, True); ok = lambda v, x: v == [(1, x)]
    back = [(s, v) for (s, _, _), v in zip(S, said) if ok(v[0], s[0]) and ok(v[1], s[1]) and ok(v[2], s[2])]
    first = [(ok(v[0], s[0]), ok(v[0], s[3])) for (s, _, _), v in zip(S, said)]
    out[f'first {c}'] = [sum(a for a, _ in first), sum(b for _, b in first)]; out[f'second {c}'] = [sum(ok(v[3], s[0]) for s, v in back), sum(ok(v[3], s[3]) for s, v in back), len(back)]
# only rows in which the learner was torn at the first choice (going back had 30 to 70 percent of the two chances)
n = t1 = t2 = p1 = 0
for c in (.375, .5, .625):
    S, said, P = run(d.LED, 'morph', c, 600, True)
    for i, ((s, _, a), v) in enumerate(zip(S, said)):
        f, g = float(P[i, a[3] + 1, s[0]]), float(P[i, a[3] + 1, s[3]])
        if f + g > .5 and .3 < f / (f + g) < .7:
            n += 1; p1 += f / (f + g)
            if all(v[j] == [(1, s[j])] for j in range(3)): f, g = float(P[i, a[6] + 1, s[0]]), float(P[i, a[6] + 1, s[3]]); t1 += 1; t2 += f / (f + g)
out['torn'] = dict(rows=n, first=p1 / n, went_back=t1, second=t2 / t1)
K = [[d.sort(v, s) for (s, _, _), v in zip(*run(d.LED, 'cued', c, 400, False)[:2])] for c in (0, 1)]
out['flip'] = {f'{a}>{b}': sum(x == a and y == b for x, y in zip(*K)) / 4 for a in ('on', 'over') for b in ('on', 'over')}
for c in (0, 1):
    S, said, P = run(d.UNLED, 'morph', c, 400, False); f = lambda k: sum(float(P[i, a[3] + 1, s[k]]) for i, (s, _, a) in enumerate(S)) / 4; out[f'unled {"over" if c else "on"}'] = dict(four=f(3), one=f(0), silent=sum(float(P[i, a[3] + 1, 0]) for i, (_, _, a) in enumerate(S)) / 4)
print(json.dumps(out))
