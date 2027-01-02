"""Does a counted thing have a place? python place.py GROUP REPLICATE

The parent leads along a row with the words of a song, in step, but passes one or two things in silence and then takes up the
song again where it would have been: one two _ four five. Afterwards attention goes back to one of the things.
  label   the thing had its word said: remembering the word is enough
  place   the thing was passed in silence: its word was never said there, and follows only from where it stands
Everyone is raised with fifty songs led along fingers, with such silences, and with going back, when the thing's word is said
again. Other lines get ordinary names, with silences and going back in the same way. GROUP:
  spoken  on going back, the parent only ever goes to things that had their word said. Going back to a silent one is never met
  both    on fingers, the parent also goes back to silent ones, and says the word that belongs there. Never on anything else
Tests: fingers; new, a row of a sort never met, where nobody has ever gone back; songs led and songs only sung alone; and names,
a new row with ordinary names, where a thing passed in silence has no name to expect. Said = the likeliest at the moment a word is due."""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q, numseq_many as y
from row_model import RowLearner, loss_fn
LED, UNLED = y.SONGS[:50], y.SONGS[50:90]

def row(R, base, words, mute, back, told=()):
    """back: the things gone back to. told: those of them whose word the parent says."""
    n = len(words); e = w.Episode(R); rest = q.gaps(R, n); q.looks(e, R, n, base); q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: words[j] for j in range(n) if j not in mute})
    for b in back:
        for k in range(R.randint(2, 3)): e.step(b, 'jump' if k == 0 else 'none', words[b] if k == 1 and b in told else w.SIL, w.CARE_ZERO if k == 0 else w.CARE_NONE)
    return e
def scene(R, both):
    u = R.random()
    if u < .3: return y.sung(R, R.choice(y.SONGS[:90]))
    n = R.randint(3, 7); song = u < .75; words = R.choice(LED)[:n] if song else w.names_for(R, n); base = h.SKIN if song else R.choice(h.SORT)
    if not song and R.random() < .3: return row(R, base, words, range(n), ())                     # led along in silence
    mute = R.sample(range(1, n), R.randint(1, 2)) if R.random() < .5 else []
    can = [j for j in range(n) if j not in mute or (both and song)]
    back = R.sample(can, min(len(can), R.randint(1, 3))) if R.random() < .7 else []
    if both and song and mute and back and R.random() < .5: back[0] = R.choice(mute); back = list(dict.fromkeys(back))
    return row(R, base, words, mute, back, back)

@torch.no_grad()
def ask(m, kind, ground, N=300):
    E, W = [], []
    for i in range(N):
        R = random.Random(f'place{i}'); s = {'led': LED, 'unled': UNLED}.get(ground.split()[-1], LED); s = s[i % len(s)][:6]; s = w.names_for(R, 6) if ground == 'names' else s
        g = R.randrange(1, 5); o = R.choice([j for j in range(5) if j != g]); b = g if kind == 'place' else o
        e = row(R, h.SKIN if ground.startswith('fingers') else h.vec(R), s, [g], ()); e.step(b, 'jump', w.SIL, w.CARE_ZERO); E.append(e); W.append((s, b))
    x = {k: torch.from_numpy(v) for k, v in w.collate(E).items()}; L = x['on'].sum(1) - 1; p = m(x)['word'][torch.arange(N), L].softmax(-1); a = p.argmax(-1).tolist(); u = (p[:, 1:].argmax(-1) + 1).tolist(); f = lambda c: sum(map(c, range(N))) / N
    at = lambda v, i, d: 0 <= W[i][1] + d < 6 and v[i] == W[i][0][W[i][1] + d]
    return dict(right=f(lambda i: at(a, i, 0)), before=f(lambda i: at(a, i, -1)), after=f(lambda i: at(a, i, 1)), row=f(lambda i: a[i] in W[i][0]), silent=f(lambda i: a[i] == 0), under=f(lambda i: at(u, i, 0)), chance=f(lambda i: float(p[i, W[i][0][W[i][1]]])))
def exam(m): m.eval(); r = {f'{k}, {g}': ask(m, k, g) for g in ('fingers led', 'new led', 'fingers unled', 'new unled', 'names') for k in ('label', 'place')}; m.train(); return r
show = lambda r: ' | '.join(f"{k}: {100 * v['right']:.0f}" + (f" (before {100 * v['before']:.0f} after {100 * v['after']:.0f} silent {100 * v['silent']:.0f})" if 'place' in k else '') for k, v in r.items())

def main(a):
    torch.set_num_threads(1); torch.manual_seed(a.rep); R = random.Random(f'{a.rep}-{a.group}-place'); t0 = last = time.time(); hist = []; m = RowLearner(d=64, layers=2, heads=4)
    if a.source: m.load_state_dict(torch.load(f'{a.source}_r{a.rep}.pt')['model']); R = random.Random(f'{a.rep}-{a.group}-more'); hist.append(dict(step=0, tests=exam(m)))
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01); os.makedirs(a.out, exist_ok=True)
    for s in range(1, a.steps + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * min(1, max(.05, (a.steps - s) / 1500))
        x = {k: torch.from_numpy(v) for k, v in w.collate([scene(R, a.group == 'both') for _ in range(64)]).items()}; l = loss_fn(m(x), x); opt.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {a.group} {a.rep} step {s} loss {l.item():.3f}', flush=True)
        if s % (500 if a.source else 1500) == 0 or s == a.steps: hist.append(dict(step=s, tests=exam(m))); print(a.group, a.rep, s, f'{time.time() - t0:.0f}s', show(hist[-1]['tests']), flush=True)
    json.dump(dict(group=a.group, rep=a.rep, hist=hist), open(f'{a.out}/{a.name or a.group}_r{a.rep}.json', 'w'), indent=1); torch.save(dict(model=m.state_dict()), f'{a.out}/{a.name or a.group}_r{a.rep}.pt')
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('group', choices=('spoken', 'both')); p.add_argument('rep', type=int); p.add_argument('--steps', type=int, default=9000); p.add_argument('--source', default='', help='go on from these learners'); p.add_argument('--name', default=''); p.add_argument('--out', default='runs/place1'); main(p.parse_args())
