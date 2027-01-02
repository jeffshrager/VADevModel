"""How many: the last word comes to stand for all the things. python how_many.py START REPLICATE

START is what the learner brings: numseq (led through fifty of ninety songs, runs/many7/upto7), songs (the same songs,
never led; made here with --pretrain), or fresh. Then every learner lives in the same new world. As before it hears
songs and is led along two to seven fingers through fifty songs. New: after two to five fingers the parent's attention
often sweeps over them all, nothing else is attended to, and the last word is said once more. This is done with half
of the led songs, and never after six or seven. Other lines and heaps are swept too, followed by a fresh name or silence.

Tests, on blocks. After the parent has counted aloud and swept: is the word the last one, the one after it, another, or
nothing? For songs swept before, songs led but never swept, and songs never led; for three to five things and six or
seven. 'kept': the parent says three words, leads on in silence to the end, and sweeps, so the last word was never
heard. 'back': after the sweep attention goes back to one of the things. Is the number it had expected?"""
import argparse, collections, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q, numseq_many as y
from row_model import RowLearner, loss_fn

y.KNOWN, LED, SWEPT, OFTEN = 90, 50, 25, .8
SET = dict(swept=y.SONGS[:SWEPT], led=y.SONGS[SWEPT:LED], unmet=y.SONGS[LED:90])
def sweeps(n):
    """How many of the led songs are ever swept."""
    global SWEPT; SWEPT = n; SET.update(swept=y.SONGS[:n], led=y.SONGS[n:LED]); [SET.pop(k) for k in list(SET) if not SET[k]]
def sweep(e, word):
    e.step(move='none', care=w.CARE_SWEEP); e.step(word=word, care=w.CARE_NONE); e.step(); return e
def led(R):
    k = R.randrange(LED); s = y.SONGS[k]; e = w.Episode(R); n = R.randint(2, 7); rest = q.gaps(R, n); q.looks(e, R, n, h.SKIN)
    q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: s[j] for j in range(n)})
    return sweep(e, s[n - 1]) if k < SWEPT and n <= 5 and R.random() < OFTEN else e
def other(R):
    e = y.loose(R); return sweep(e, w.SIL if R.random() < .5 else w.names_for(R, 1)[0]) if R.random() < .5 else e
def scene(R, lead=True):
    u = R.random()
    if not lead: return y.sung(R, R.choice(y.SONGS[:90])) if u < .55 else y.loose(R)
    return y.sung(R, R.choice(y.SONGS[:90])) if u < .3 else led(R) if u < .75 else other(R)

@torch.no_grad()
def ask(m, songs, sizes, said=None, back=False, N=150, thing=None):
    R = random.Random('ask'); E, want = [], []
    for _ in range(N):
        s = R.choice(songs); n = R.choice(sizes); e = w.Episode(R); rest = q.gaps(R, n); q.looks(e, R, n, thing)
        q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: s[j] for j in range(said or n)})
        if back: sweep(e, s[n - 1]); i = R.randrange(n - 1); e.step(i, 'jump', care=w.CARE_ZERO); want.append((s[i], s[n - 1], s))
        else: e.step(move='none', care=w.CARE_SWEEP); want.append((s[n - 1], s[n] if n < 7 else -1, s))
        E.append(e)
    x = {a: torch.from_numpy(v) for a, v in w.collate(E).items()}; L = x['on'].sum(1) - 1; p = m(x)['word'][torch.arange(N), L]; a = p.argmax(-1).tolist(); b = (p[:, 1:].argmax(-1) + 1).tolist()
    return dict(right=sum(v == t[0] for v, t in zip(a, want)) / N, second=sum(v == t[1] for v, t in zip(a, want)) / N, silent=sum(v == 0 for v in a) / N, under=sum(v == t[0] for v, t in zip(b, want)) / N)

def exam(m, N=150):
    m.eval(); r = {}
    for k, S in SET.items():
        r[k + ' 3-5'] = ask(m, S, (3, 4, 5), N=N); r[k + ' 6-7'] = ask(m, S, (6, 7), N=N); r[k + ' kept'] = ask(m, S, (5, 6, 7), said=3, N=N)
    r['back'] = ask(m, SET['swept'], (4, 5), back=True, N=N); m.train(); return r
def show(r): return ' | '.join(f"{k}: {100 * v['right']:.0f}" + (f" under {100 * v['under']:.0f} last again {100 * v['second']:.0f}" if k == 'back' else f" ({100 * v['under']:.0f})" if 'kept' in k else '') for k, v in r.items())

def main(a):
    torch.set_num_threads(1); torch.manual_seed(a.rep); R = random.Random(f'{a.rep}-{a.start}-howmany{a.pretrain}'); t0 = last = time.time(); hist = []
    m = RowLearner(d=64, layers=2, heads=4); src = dict(numseq=f'runs/many7/upto7/many_50of90_r{a.rep}.pt', songs=f'{a.out}/songs_r{a.rep}.pt').get(a.start)
    if src and not a.pretrain: m.load_state_dict(torch.load(src)['model'])
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(0, a.steps + 1):
        if not a.pretrain and s in {0, 50, 100, 150, 200, 300, 400, 600, 800, 1000, 1250, 1500, 2000, 2500, 3000, 4000, 5000, 6000}:
            hist.append(dict(step=s, **exam(m))); print(a.start, a.rep, s, f'{time.time() - t0:.0f}s', show({k: v for k, v in hist[-1].items() if k != 'step'}), flush=True)
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, (s + 1) / 200) * min(1, max(.05, (a.steps - s) / 1500))
        x = {k: torch.from_numpy(v) for k, v in w.collate([scene(R, not a.pretrain) for _ in range(64)]).items()}
        loss = loss_fn(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {a.start} {a.rep} step {s} loss {loss.item():.3f}', flush=True)
    if a.pretrain: torch.save(dict(model=m.state_dict()), f'{a.out}/songs_r{a.rep}.pt'); print('songs learned', f'{loss.item():.3f}')
    else: json.dump(dict(start=a.start, rep=a.rep, hist=hist), open(f'{a.out}/{a.start}_r{a.rep}.json', 'w'), indent=1); torch.save(dict(model=m.state_dict()), f'{a.out}/{a.start}_r{a.rep}_done.pt')

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('start', choices=('numseq', 'songs', 'fresh')); p.add_argument('rep', type=int); p.add_argument('--steps', type=int, default=6000); p.add_argument('--out', default='runs/many_how1'); p.add_argument('--pretrain', action='store_true'); p.add_argument('--swept', type=int, default=25); p.add_argument('--often', type=float, default=.8)
    a = p.parse_args(); sweeps(a.swept); OFTEN = a.often; os.makedirs(a.out, exist_ok=True); main(a)
