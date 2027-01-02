"""One song after another put onto things: does each come sooner than the last? python piggies.py hear|live ORDER PAST REPLICATE

Four songs of seven words, no word in two of them (which words is drawn anew for each replicate):
  piggies     led along toes only
  count     led along anything, and kept up more often than the others
  alphabet  led along one sort of thing, and days along another
First everyone hears all four, sung alone, and is led along things in silence or with names at odd moments ('hear'; the
same learner then begins every condition of its replicate). Then the songs are led one at a time, earlier ones being kept up.
ORDER = piggies (piggies count alphabet days) or count (count piggies alphabet days); in odd replicates days come before alphabet.
PAST, what the learner went through before each song:
  led     the earlier songs were led, each word as attention arrives
  out     the same songs along the same things, the words on a clock of their own
  apart   the same songs, and the same leading, never at the same time
For 'out' and 'apart' a copy of the learner is taken at each song and led through that song in step, which is timed; the
learner itself goes on in its own way. At the end all are led through the count, with a sweep and the last word again.
Test: the parent says three words along seven things and leads on in silence, and the learner speaks: the right word, alone,
as attention arrives, over the fourth to seventh thing. On the song's own things and on things never seen. At step 0 the
song has never been led. 'how many': the count said along three to five new things, then a sweep: is the last word due?"""
import argparse, copy, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q, how_many as hm
from row_model import RowLearner, loss_fn

NAMED = w.NNAME - 1; w.names_for = lambda R, n: [w.NNUM + 1 + i for i in R.sample(range(NAMED), n)]      # one name is freed to be a song word
WORDS = [i for i in range(1, w.NW) if not w.is_name(i)] + [w.NNUM + w.NNAME]
LOOK = dict(piggies=h.SKIN, count=None, alphabet=h.SORT[0], days=h.SORT[1]); NAMES = list(LOOK)
def songs(rep): W = random.Random(f'words{rep}').sample(WORDS, 28); return {n: W[7 * i:7 * i + 7] for i, n in enumerate(NAMES)}
def order(first, rep): a = ['alphabet', 'days']; return (['piggies', 'count'] if first == 'piggies' else ['count', 'piggies']) + (a[::-1] if rep % 2 else a)

def sung(R, s): e = w.Episode(R); g = q.gaps(R, 7); return q.play(e, 7, g, None, {sum(g[:j]) + 1: s[j] for j in range(7)}, lead=False)
def along(R, look, words=(), how='led', n=None):
    """Led along n things. The words in step, or on their own clock, or none."""
    e = w.Episode(R); n = n or R.randint(2, 7); rest = q.gaps(R, n); q.looks(e, R, n, look or h.vec(R)); T = sum(rest)
    if not words: at = []
    elif how == 'led': at = [sum(rest[:j]) + 1 for j in range(n)]
    else:
        while True:
            g = q.gaps(R, n); k = R.randrange(0, 4); at = [sum(g[:j]) + k for j in range(n)]
            if at[-1] < T: break
    return q.play(e, n, rest, q.along(R), dict(zip(at, words)))
def names(R):
    e = w.Episode(R); n = R.randint(3, 7); rest = q.gaps(R, n); q.looks(e, R, n, R.choice(h.SORT[2:])); T = sum(rest)
    return q.play(e, n, rest, q.along(R), dict(zip(sorted(R.sample(range(1, T + 1), n)), w.names_for(R, n))) if R.random() < .5 else {})
def go(R, S, n, how):
    if how == 'apart': return sung(R, S[n]) if R.random() < .5 else along(R, LOOK[n])
    return along(R, LOOK[n], S[n], how)
def scene(R, S, now, before, how, past, swept=False):
    """now: the song being brought in, and how. before: the songs already had, which go on in the learner's own way."""
    u = R.random()
    if u < .25: return sung(R, S[R.choice(NAMES)])
    if u < .45 or (u < .65 and not before): return names(R)
    if u < .65: return go(R, S, R.choice([b for b in before for _ in range(3 if b == 'count' else 1)]), past)
    if swept: n = R.randint(2, 7); e = along(R, None, S['count'], n=n); return hm.sweep(e, S['count'][n - 1]) if n <= 5 else e
    return go(R, S, now, how)

@torch.no_grad()
def says(m, s, look, N=60, n=7, said=3):
    R = random.Random('says'); E, at = [], []
    for _ in range(N):
        e = w.Episode(R); rest = q.gaps(R, n); q.looks(e, R, n, look or h.vec(R)); q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: s[j] for j in range(said)}); E.append(e); at.append([sum(rest[:j]) for j in range(n)] + [sum(rest)])
    x = {k: torch.from_numpy(v) for k, v in w.collate(E).items()}; L = x['word'].shape[1]; begin = torch.tensor([a[said - 1] + 2 for a in at]); end = x['on'].sum(1)
    for t in range(int(begin.min()), L):
        p = m({k: v[:, :t] for k, v in x.items()})['word'][:, -1].argmax(-1); x['word'][:, t] = torch.where((t >= begin) & (t < end), p, x['word'][:, t])
    return sum([(t - a[j], int(x['word'][i, t])) for t in range(a[j], a[j + 1]) if x['word'][i, t]] == [(1, s[j])] for i, a in enumerate(at) for j in range(said, n)) / (N * (n - said))
def many(m, s, N=150):
    R = random.Random('many'); E, want = [], []
    for _ in range(N): n = R.randint(3, 5); e = along(R, None, s, n=n); e.step(move='none', care=w.CARE_SWEEP); E.append(e); want.append(s[n - 1])
    with torch.no_grad(): x = {k: torch.from_numpy(v) for k, v in w.collate(E).items()}; p = m(x)['word'][torch.arange(N), x['on'].sum(1) - 1].argmax(-1)
    return sum(int(a) == b for a, b in zip(p, want)) / N

FINE = False
GRID = lambda S: sorted({*range(0, 61, 4), 80, 100, 150, 200, 300, 400, S} if FINE else {*range(0, 201, 20), *range(250, S + 1, 50)})
def train(m, draw, steps, test=None, tag='', warm=50):
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01); hist = []; last = time.time()
    for s in range(steps + 1):
        if test and s in GRID(steps): m.eval(); hist.append(dict(step=s, **test(m))); m.train()
        if s == steps: break
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, (s + 1) / warm)
        x = {k: torch.from_numpy(v) for k, v in w.collate([draw() for _ in range(64)]).items()}; l = loss_fn(m(x), x); opt.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {tag} step {s} loss {l.item():.3f}', flush=True)
    return hist

def main(a):
    torch.set_num_threads(1); torch.manual_seed(a.rep); S = songs(a.rep); t0 = time.time(); m = RowLearner(d=64, layers=2, heads=4); os.makedirs(a.out, exist_ok=True)
    if a.what == 'hear':
        R = random.Random(f'{a.rep}-hear'); train(m, lambda: sung(R, S[R.choice(NAMES)]) if R.random() < .5 else names(R) if R.random() < .5 else along(R, LOOK[R.choice(NAMES)]), a.steps or 2500, tag=f'hear {a.rep}', warm=200)
        R = random.Random('x'); x = {k: torch.from_numpy(v) for k, v in w.collate([sung(R, S[n]) for n in NAMES for _ in range(40)]).items()}; p = m(x)['word'][:, :-1, 1:].argmax(-1) + 1; z = x['word'][:, 1:]; on = z > 0; on &= on.cumsum(1) > 1
        print('heard', a.rep, f'{time.time() - t0:.0f}s next word of a song, when one is due, right {100 * float((p == z)[on].float().mean()):.0f}%', flush=True); torch.save(dict(model=m.state_dict()), f'{a.out}/hear_r{a.rep}.pt'); return
    m.load_state_dict(torch.load(f'{a.out}/hear_r{a.rep}.pt')['model']); O = order(a.order, a.rep); res = []; tag = f'{a.order} {a.past} {a.rep}'; steps = a.steps or 600
    test = lambda n: lambda m: dict(own=says(m, S[n], LOOK[n]), new=says(m, S[n], h.SORT[7]))
    for i, n in enumerate(O):
        mk = lambda how, R: lambda: scene(R, S, n, O[:i], how, a.past)
        if a.past != 'led': c = copy.deepcopy(m); H = train(c, mk('led', random.Random(f'{a.rep}-{i}')), steps, test(n), f'{tag} {n}'); train(m, mk(a.past, random.Random(f'{a.rep}-{i}-own')), steps, tag=f'{tag} {n} own way')
        else: H = train(m, mk('led', random.Random(f'{a.rep}-{i}')), steps, test(n), f'{tag} {n}')
        res.append(dict(song=n, place=i + 1, hist=H)); print(tag, n, f'{time.time() - t0:.0f}s', ' '.join(f"{z['step']}:{100 * z['own']:.0f}/{100 * z['new']:.0f}" for z in H), flush=True)
    R = random.Random(f'{a.rep}-many'); H = train(m, lambda: scene(R, S, 'count', O, 'led', a.past, True), steps, lambda m: dict(many=many(m, S['count'])), f'{tag} how many')
    res.append(dict(song='how many', place=5, hist=H)); print(tag, 'how many', f'{time.time() - t0:.0f}s', ' '.join(f"{z['step']}:{100 * z['many']:.0f}" for z in H), flush=True)
    json.dump(dict(order=a.order, past=a.past, rep=a.rep, songs=res), open(f'{a.out}/{a.order}_{a.past}_r{a.rep}.json', 'w'), indent=1); torch.save(dict(model=m.state_dict()), f'{a.out}/{a.order}_{a.past}_r{a.rep}.pt')

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('what', choices=('hear', 'live')); p.add_argument('order', choices=('piggies', 'count', '-')); p.add_argument('past', choices=('led', 'out', 'apart', '-')); p.add_argument('rep', type=int); p.add_argument('--steps', type=int, default=0); p.add_argument('--out', default='runs/piggies1'); p.add_argument('--fine', action='store_true'); a = p.parse_args(); FINE = a.fine; main(a)
