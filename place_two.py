"""Place, or only the missing word? python place_two.py LEARNER.pt -> json. Two things are passed in silence, and attention goes back to one of them.
right: its own word. other: the word of the other silent thing. 'The word that is missing' would give the two equally often.
'same row': the very same row, going back to the one and to the other: both right."""
import json, random, sys, torch, row_world as w, hand_world as h, place as p
from row_model import load_small
torch.set_num_threads(1); m = load_small(sys.argv[1]); out = {}
for ground in ('fingers', 'new'):
    for far in ('side by side', 'apart'):
        E, W = [], []
        for i in range(400):
            s = p.LED[i % 50][:7]; R = random.Random(f'two{i}'); g = sorted(R.sample(range(1, 6), 2))
            while (g[1] - g[0] == 1) != (far == 'side by side'): g = sorted(R.sample(range(1, 6), 2))
            for b, o in (g, g[::-1]): Q = random.Random(f'row{i}'); e = p.row(Q, h.SKIN if ground == 'fingers' else h.vec(Q), s, g, ()); e.step(b, 'jump', w.SIL, w.CARE_ZERO); E.append(e); W.append((s[b], s[o], b == g[0]))
        x = {k: torch.from_numpy(v) for k, v in w.collate(E).items()}
        with torch.no_grad(): a = m(x)['word'][torch.arange(len(E)), x['on'].sum(1) - 1].argmax(-1).tolist()
        ok = [v == c[0] for v, c in zip(a, W)]; n = len(ok)
        out[f'{ground}, {far}'] = dict(right=100 * sum(ok) / n, other=100 * sum(v == c[1] for v, c in zip(a, W)) / n, same_row=100 * sum(x and y for x, y in zip(ok[::2], ok[1::2])) / (n / 2), first=200 * sum(ok[::2]) / n, second=200 * sum(ok[1::2]) / n)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
