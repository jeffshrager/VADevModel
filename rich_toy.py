"""A richer toy, which is told how far to go. python rich_toy.py raise|play GROUP REPLICATE

Three views. The enumerable view and starting over, as in two_views.py, and
  until   something is named first, then a song is sung, or a run of happenings goes by, and it ends when the thing named comes.
          Without the view: something is named first in the same way, and the end comes at some other place
GROUP = all, noenum, noover, nountil, none: which are missing. All are raised on the same amount of the same things.
The toy: the parent says a word of a song. The toy goes through its cards, over and over; in the pause after each run the
parent counts it, with that song; when the word said at the start has come, the toy stops. So its model has three parts: what
each card does, that it starts over, and when it stops. Fifty songs are used with toys; all ninety go on being heard.
  again   the second run: every happening right (as toy.py)
  stop    two runs have been counted. The toy was told the second word, or a later one: is attention expected back at the
          first card only in the second case? Both must be right. 'stop new': with songs never used with toys or fingers"""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q, numseq_many as y, two_views as v

GROUPS = dict(all=(1, 1, 1), noenum=(0, 1, 1), noover=(1, 0, 1), nountil=(1, 1, 0), none=(0, 0, 0))
GRID = list(range(0, 201, 20)) + [250, 300, 400, 500, 650, 800, 1000, 1250, 1500, 2000, 2500, 3000]
def until(R, real, song=None, goal=None, stop=None):
    """Gives also the moment of the last thing said or done."""
    e = w.Episode(R); e.act = []; sung = song is not None or R.random() < .5; line = song or (R.choice(y.SONGS[:90]) if sung else R.sample(range(1, v.NA), 7))
    goal = R.randrange(1, 6) if goal is None else goal; stop = stop if stop is not None else goal if real else R.choice([j for j in range(1, 6) if j != goal])
    def s(x=0): e.step(word=x if sung else w.SIL); e.act.append(0 if sung else x)
    s(); s(line[goal]); s(); s()
    for j in range(stop + 1): [s() for _ in range(R.randint(1, 3))]; s(line[j]); last = len(e.act) - 1
    for _ in range(6): s()
    return e, last
def grow(R, G):
    u = R.random(); enum, over, unt = G
    if u < .2: return y.sung(R, R.choice(y.SONGS[:90]))
    if u < .45: return v.deeds(R, enum) if v.WIDE and R.random() < .5 else y.led(R, R.choice(y.SONGS[:50])) if enum else v.apart(R)
    if u < .55: return y.loose(R)
    return v.happen(R, R.randint(2, 4), R.randint(2, 4), over)[0] if u < .8 else until(R, unt)[0]
def toy(R, k, runs, song, told, more=0):
    """more: moments of quiet after the last run."""
    e = w.Episode(R); e.act = []; q.looks(e, R, k, h.vec(R)); does = R.sample(range(1, v.NA), k); way = q.along(R); at, pause = [], []
    def s(a=0, **z): e.step(**z); e.act.append(a)
    s(); s(word=song[told]); s()
    for l in range(runs):
        for c in range(k):
            s(obj=c, move=way(c), care=w.CARE_ZERO); at.append((len(e.act) - 1, does[c])); s(obj=c, a=does[c])
            if R.random() < .5: s(obj=c)
        s(); s(word=song[l]); s(); pause.append(len(e.act) - 1)
    for _ in range(more): s()
    return e, at, pause
def played(R):
    if R.random() < .3: return y.sung(R, R.choice(y.SONGS[:90]))
    k = R.randint(2, 3); n = R.randint(2, 4 if k == 2 else 3); return toy(R, k, n, R.choice(y.SONGS[:50]), n - 1, 3)[0]

@torch.no_grad()
def exam(m, N=150):
    m.eval(); R = random.Random('rich'); r = {}
    S = [toy(R, 3, 2, R.choice(y.SONGS[:50]), 2) for _ in range(N)]; x = v.collate([e for e, *_ in S]); a = m(x)['act'].argmax(-1); r['again'] = sum(all(int(a[i, t]) == d for t, d in at[3:]) for i, (_, at, _) in enumerate(S)) / N
    for name, songs in (('stop', y.SONGS[:50]), ('stop new', y.SONGS[50:90])):
        ok = []
        for told in (1, 2):
            S = [toy(random.Random(f'{name}{i}'), 2, 2, songs[i % len(songs)], told if told == 1 else 2 + i % 2) for i in range(N)]; x = v.collate([e for e, *_ in S]); c = m(x)['care'].softmax(-1)
            ok.append([(float(c[i, p[1], 0]) > .5) == (told == 1) for i, (_, _, p) in enumerate(S)])
        r[name] = sum(a and b for a, b in zip(*ok)) / N
    Z = []
    for i in range(N): R2 = random.Random(f'u{i}'); g = y.SONGS[50 + i % 40]; Z += [until(random.Random(f'u{i}'), True, g, 2, 2), until(random.Random(f'u{i}'), True, g, 4, 2)]
    p = m(v.collate([e for e, _ in Z]))['word'].softmax(-1); z = [float(p[i, t + 3, 0]) > .5 for i, (_, t) in enumerate(Z)]; r['until'] = sum(a and not b for a, b in zip(z[::2], z[1::2])) / N
    m.train(); return r

def main(a):
    torch.set_num_threads(1); torch.manual_seed(a.rep); R = random.Random(f'{a.rep}-{a.group}-{a.what}'); t0 = last = time.time(); hist = []; m = v.TwoLearner(); play = a.what == 'play'; steps = a.steps or (2000 if play else 9000)
    if play: m.load_state_dict(torch.load(f'{a.source}/{a.group}_r{a.rep}.pt')['model']); R = random.Random(f'{a.rep}-rich')
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(steps + 1):
        if (s in GRID) if play else s and (s % 3000 == 0 or s == steps): hist.append(dict(step=s, **(exam(m) if play else dict(v.exam(m), **exam(m))))); print(a.what, a.group, a.rep, s, f'{time.time() - t0:.0f}s', ' | '.join(f"{k} " + (f'{100 * u:.0f}' if not isinstance(u, list) else ' '.join(f'{100 * c:.0f}' for c in u)) for k, u in hist[-1].items() if k != 'step'), flush=True)
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, (s + 1) / (50 if play else 200)) * (1 if play else min(1, max(.05, (steps - s) / 1500)))
        x = v.collate([played(R) if play else grow(R, GROUPS[a.group]) for _ in range(64)]); loss = v.loss_two(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {a.what} {a.group} {a.rep} step {s} loss {loss.item():.3f}', flush=True)
    f = f'{a.out}/{a.group}_r{a.rep}'; json.dump(dict(group=a.group, rep=a.rep, hist=hist), open(f + '.json', 'w'), indent=1); torch.save(dict(model=m.state_dict()), f + '.pt')

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('what', choices=('raise', 'play')); p.add_argument('group', choices=list(GROUPS)); p.add_argument('rep', type=int); p.add_argument('--steps', type=int, default=0); p.add_argument('--out', required=True); p.add_argument('--source', default=''); p.add_argument('--wide', default='')
    a = p.parse_args(); v.WIDE = a.wide; os.makedirs(a.out, exist_ok=True); main(a)
