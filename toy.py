"""A new thing: a toy that loops. Do two views make its model sooner? python toy.py GROUP REPLICATE

GROUP (both, enum, over, neither: learners of two_views.py; fresh: no past) says what the learner brings. All then meet
the same toys. A toy has two to four cards never seen before. Attention goes along them, one way, and at each card, in step,
there is a happening: which card does what is new for each toy. At the end there is a pause, attention goes back to the
first card, and it all starts over, two to four times through. With half of the toys the parent counts the times through: in
the pause after each, the next word of one of twenty-five songs.
Measured from the first steps on, for toys never met:
  form      the first time through: when attention arrives a happening is expected, and at other moments it is not
  again     the second time through: the right happening, expected more than none, at every card of the toy
  five      the same with five cards, which are never met
  mixed     the second time through the cards come in another order: the card's own happening, or the one due by order?
  times     after "one, two" times through: in the pause, is the third word expected? Songs never used with toys or fingers
            ('used': songs used with toys; 'song alone': are the never-used songs still known? With --sing they are still heard)"""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q, numseq_many as y, two_views as v

GRID = [0, 10, 20, 30, 40, 60, 80, 100, 130, 160, 200, 250, 300, 400, 500, 650, 800, 1000, 1250, 1500, 2000, 2500, 3000]; NS = 25; SING = 0
def toy(R, k, laps, song=None, mixed=False):
    e = w.Episode(R); e.act = []; q.looks(e, R, k, h.vec(R)); does = R.sample(range(1, v.NA), k); way = q.along(R); at, ends = [], []
    def s(a=0, **z): e.step(**z); e.act.append(a)
    for l in range(laps):
        order = list(range(k))
        if mixed and l:
            while any(a == b for a, b in zip(order, range(k))): R.shuffle(order)
        for j, c in enumerate(order):
            s(obj=c, move=way(j), care=w.CARE_ZERO); at.append((len(e.act) - 1, c, does[c], does[j])); s(obj=c, a=does[c])
            if R.random() < .5: s(obj=c)
        s(); ends.append(len(e.act) - 1); s(word=song[l] if song else w.SIL); s()
    return e, at, ends
def scene(R):
    if R.random() < SING: return y.sung(R, R.choice(y.SONGS[:90]))
    k = R.randint(2, 4); return toy(R, k, R.randint(2, 4 if k < 4 else 3), R.choice(y.SONGS[:NS]) if R.random() < .5 else None)[0]

@torch.no_grad()
def exam(m, N=150):
    m.eval(); R = random.Random('toys'); r = {}
    for name, k, mix in (('again', 3, False), ('five', 5, False), ('mixed', 4, True)):
        S = [toy(R, k, 2, mixed=mix) for _ in range(N)]; x = v.collate([e for e, _, _ in S]); p = m(x)['act']; a = p.argmax(-1); best = p[..., 1:].argmax(-1) + 1; on = x['on']
        if mix: r['mixed card'], r['mixed order'] = (sum(int(best[i, t]) == z[f] for i, (_, at, _) in enumerate(S) for t, *z in at[k:]) / (N * k) for f in (1, 2)); continue
        r[name] = sum(all(int(a[i, t]) == d for t, _, d, _ in at[k:]) for i, (_, at, _) in enumerate(S)) / N; r[name + ' best'] = sum(int(best[i, t]) == d for i, (_, at, _) in enumerate(S) for t, _, d, _ in at[k:]) / (N * k)
        if k == 3: r['form'] = sum(all((int(a[i, t]) > 0) == (t in {u for u, *_ in at[:k]}) for t in range(ends[0])) for i, (_, at, ends) in enumerate(S)) / N
    for pre, songs in (('', y.SONGS[50:90]), ('used ', y.SONGS[:NS])): r.update({pre + a: b for a, b in times(m, R, songs, N).items()})
    Z = []
    for _ in range(N): g = R.choice(y.SONGS[50:90]); e = y.sung(R, g); Z.append((e, [t for t, a in enumerate(e.word) if a][2], g[2]))
    p = m(v.collate([e for e, _, _ in Z]))['word']; r['song alone'] = sum(int(p[i, t - 1, 1:].argmax()) + 1 == c for i, (_, t, c) in enumerate(Z)) / N
    m.train(); return r

@torch.no_grad()
def times(m, R, songs, N):
    r = {}; S = []
    for _ in range(N): g = R.choice(songs); S.append((toy(R, 2, 3, g), g))
    x = v.collate([t[0] for t, _ in S]); p = m(x)['word']; z = [(p[i, t[2][2]], g) for i, (t, g) in enumerate(S)]
    r['times'] = sum(int(u.argmax()) == g[2] for u, g in z) / N; r['times best'] = sum(int(u[1:].argmax()) + 1 == g[2] for u, g in z) / N; r['times any'] = sum(int(u.argmax()) > 0 for u, _ in z) / N
    return r
show = lambda r: ' | '.join(f'{k} {100 * u:.0f}' for k, u in r.items() if k != 'step')

def main(a):
    torch.set_num_threads(1); torch.manual_seed(a.rep); R = random.Random(f'{a.rep}-toy'); t0 = last = time.time(); hist = []; m = v.TwoLearner()
    if a.group != 'fresh': m.load_state_dict(torch.load(f'{a.source}/{a.group}_r{a.rep}.pt')['model'])
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(a.steps + 1):
        if s in GRID: hist.append(dict(step=s, **exam(m))); print(a.group, a.rep, s, f'{time.time() - t0:.0f}s', show(hist[-1]), flush=True)
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, (s + 1) / 50)
        x = v.collate([scene(R) for _ in range(64)]); loss = v.loss_two(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {a.group} {a.rep} step {s} loss {loss.item():.3f}', flush=True)
    json.dump(dict(group=a.group, rep=a.rep, hist=hist), open(f'{a.out}/{a.group}_r{a.rep}.json', 'w'), indent=1); torch.save(dict(model=m.state_dict()), f'{a.out}/{a.group}_r{a.rep}.pt')

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('group', choices=('both', 'enum', 'over', 'neither', 'fresh')); p.add_argument('rep', type=int); p.add_argument('--steps', type=int, default=3000); p.add_argument('--out', default='runs/toy1'); p.add_argument('--source', default='runs/two1'); p.add_argument('--songs', type=int, default=25); p.add_argument('--fine', action='store_true'); p.add_argument('--sing', type=float, default=0)
    a = p.parse_args(); NS = a.songs; SING = a.sing; GRID = list(range(0, 201, 10)) + [250, 300, 400] if a.fine else GRID; os.makedirs(a.out, exist_ok=True); main(a)
