"""Does numseq come loose from its one song if many songs are led along things? python numseq_many.py LED REPLICATE

Twelve songs of seven words, sung alone throughout. LED of them (1, 4 or 11) are also led along the five fingers, in
step, their first five words only. The twelfth is never met with things. Words belong to several songs, so a song is
known by its order. Other lines and heaps are as in numseq.py; their names come from other words. With --upto N each led scene has
from two to N things instead of always five. With --loose ordinary names, when
said, come at any moments and not in step with the things. With --full the parent never
falls silent partway along; otherwise this happens in three led scenes of ten. With --songs N there are N songs, LED of
them led, and the tests average over up to eight of each sort. Test: the parent
leads along seven blocks, says the first three words of a song in step, and then only leads; the learner speaks."""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w, hand_world as h, numseq as q
from row_model import RowLearner, RecurrentLearner, loss_fn
from numseq_aloud import aloud

POOL = [i for i in range(1, w.NW) if not w.is_name(i)]; S = random.Random('songs'); SONGS = [S.sample(POOL, 7) for _ in range(200)]; KNOWN = 12; UPTO = 0; STOPS = .3; LOOSE = False

def sung(R, s):
    e = w.Episode(R); rest = q.gaps(R, 7); return q.play(e, 7, rest, None, {sum(rest[:j]) + 1: s[j] for j in range(7)}, lead=False)
def led(R, s):
    e = w.Episode(R); n = R.randint(2, UPTO) if UPTO else 5; rest = q.gaps(R, n); q.looks(e, R, n, h.SKIN); said = R.randrange(1, n) if R.random() < STOPS else n
    return q.play(e, n, rest, q.along(R), {sum(rest[:j]) + 1: s[j] for j in range(said)})
def loose(R):
    e = w.Episode(R); line = R.random() < .5; n = R.randrange(3, 8); rest = q.gaps(R, n); q.looks(e, R, n, R.choice(h.SORT) if line else None)
    names = w.names_for(R, n); words = {} if R.random() < .5 else dict(zip(sorted(R.sample(range(1, sum(rest) + 1), n)), names))
    return q.play(e, n, rest, q.along(R) if line else lambda j: 'jump', words)
def scene(R, k):
    u = R.random(); return sung(R, R.choice(SONGS[:KNOWN])) if u < .35 else led(R, R.choice(SONGS[:k])) if u < .7 else loose(R) if LOOSE else q.other(R)

def exam(m, k, N=80):
    m.eval(); out = {}
    for name, songs in (('led', SONGS[:min(k, 8)]), ('never led', SONGS[k:KNOWN][:8])):
        for thing in ('blocks', 'heap'):
            n = max(10, N // len(songs)); a = [[sum(x[j] == [(1, s[j])] for x in o) / n for j in range(3, 7)] for s in songs for o in [aloud(m, thing, 3, N=n, n=7, words=s)]]
            out[f'{name}, {thing}'] = [sum(c) / len(a) for c in zip(*a)]
    m.train(); return out

def main(k, rep, out, steps=6000, lstm=False):
    torch.set_num_threads(1); torch.manual_seed(rep); R = random.Random(f'{rep}-{k}-many'); t0 = last = time.time(); hist = []
    m = RecurrentLearner() if lstm else RowLearner(d=64, layers=2, heads=4); opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(1, steps + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * min(1, max(.05, (steps - s) / 1500))
        x = {a: torch.from_numpy(v) for a, v in w.collate([scene(R, k) for _ in range(64)]).items()}
        loss = loss_fn(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {k} {rep} step {s} loss {loss.item():.3f}', flush=True)
        if s % 500 == 0:
            e = exam(m, k); hist.append(dict(step=s, **e)); print(k, 'led, learner', rep, s, f'{time.time() - t0:.0f}s', ' | '.join(f'{a}: ' + ' '.join(f'{100 * v:.0f}' for v in b) for a, b in e.items()), flush=True)
    f = f'{out}/many_{k}of{KNOWN}_r{rep}'; json.dump(dict(led=k, rep=rep, hist=hist), open(f + '.json', 'w'), indent=1); torch.save(dict(model=m.state_dict(), kind=f'many{k}', rep=rep), f + '.pt')

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('led', type=int); a.add_argument('rep', type=int); a.add_argument('--out', default='runs/many1'); a.add_argument('--steps', type=int, default=6000); a.add_argument('--songs', type=int, default=12); a.add_argument('--upto', type=int, default=0); a.add_argument('--full', action='store_true'); a.add_argument('--loose', action='store_true'); a.add_argument('--lstm', action='store_true')
    a = a.parse_args(); KNOWN = a.songs; UPTO = a.upto; STOPS = 0 if a.full else .3; LOOSE = a.loose; os.makedirs(a.out, exist_ok=True); main(a.led, a.rep, a.out, a.steps, a.lstm)
