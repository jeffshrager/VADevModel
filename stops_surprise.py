"""Jeff: children are surprised when something that is repeating stops. Are those with starting over? python stops_surprise.py
Learners as raised, before any toy. Three happenings go by, two or three times through, and then nothing more comes. The
pause before a next round has three or four quiet moments. Surprise at each quiet moment is -log2 of the chance given to
'nothing now'. Compared with the same learners when the rounds were not repeats (new happenings each time).
NOTE: in raising, every scene ended with its last happening, so nobody has ever been shown a thing stop and stay quiet."""
import json, math, random, torch, two_views as v, rich_toy as t
QUIET = 9; torch.set_num_threads(8); out = {}
@torch.no_grad()
def one(m, same, laps, N=150):
    R = random.Random(f'stops{laps}'); S = []
    for _ in range(N):
        e, at = v.happen(R, 3, laps, same); last = at[-1]
        for _ in range(QUIET): e.step(); e.act.append(0)
        S.append((e, last, e.act[at[0]]))
    p = m(v.collate([e for e, *_ in S]))['act'].softmax(-1)
    return [[sum(-math.log2(max(float(p[i, l + q, 0]), 1e-9)) for i, (_, l, _) in enumerate(S)) / N for q in range(QUIET)],
            [sum(float(p[i, l + q, f]) for i, (_, l, f) in enumerate(S)) / N for q in range(QUIET)]]
if __name__ == '__main__':
    for g in t.GROUPS:
        for r in range(5, 17):
            m = v.TwoLearner(); m.load_state_dict(torch.load(f'runs/rich_raise/{g}_r{r}.pt')['model']); m.eval()
            for same in (True, False):
                for laps in (2, 3): out[f'{g} {r} {"repeats" if same else "new each time"} {laps}'] = one(m, same, laps)
        print('ping', g, flush=True)
        for same in ('repeats', 'new each time'):
            for laps in (2, 3):
                Z = [out[f'{g} {r} {same} {laps}'] for r in range(5, 17)]; A = lambda k, s: ' '.join(f'{s * sum(z[k][q] for z in Z) / 12:5.1f}' for q in range(QUIET))
                print(f'{g:8}{same:14}{laps} surprise (bits) {A(0, 1)} | first one expected (%) {A(1, 100)} | total by learner', [round(sum(z[0])) for z in Z])
    json.dump(out, open('results/stops_surprise.json', 'w'))
