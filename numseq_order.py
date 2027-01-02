"""Does the song have to come first? python numseq_order.py ORDER REPLICATE

A stack of views: the count as a song, then the song in step with attention to things. Two stages of training,
with other lines and heaps throughout (see numseq.py). Learners differ only in when they meet what:
  songs     stage 1 songs; stage 2 fingers counted in step, and songs now and then
  fingers   stage 1 fingers counted in step; stage 2 songs, and fingers now and then
  together  both throughout
Each gets the same number of songs and of finger countings in all. Every 250 steps the parent leads along ten
blocks, says "one two three" in step (or "do re mi"), and then only leads, while the learner speaks."""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w, numseq as q
from row_model import RowLearner, loss_fn
from numseq_aloud import aloud

ORDERS = ('songs', 'fingers', 'together'); HALF = 2500
SHARE = {('songs', 0): (.5, 0.), ('songs', 1): (.1, .5), ('fingers', 0): (0., .5), ('fingers', 1): (.5, .1)}   # songs, fingers

def scene(R, order, stage):
    u = R.random(); s, f = (.3, .3) if order == 'together' else SHARE[order, stage]
    return q.song(R) if u < s else q.hand(R, 'in') if u < s + f else q.other(R)

def exam(m, N=60):
    m.eval(); out = {}
    for thing in ('blocks', 'heap'):
        for song in ('number', 'solfa'):
            S = q.SONGS[song]; n = min(10, len(S)); o = aloud(m, thing, 3, N=N, n=n, words=S)
            out[f'{thing} {song}'] = [sum(s[j] == [(1, S[j])] for s in o) / N for j in range(3, n)]
    m.train(); return out

def main(order, rep, out):
    torch.set_num_threads(1); torch.manual_seed(rep); R = random.Random(f'{rep}-{order}-order'); t0 = last = time.time(); hist = []
    m = RowLearner(d=64, layers=2, heads=4); opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=.01)
    for s in range(1, 2 * HALF + 1):
        for g in opt.param_groups: g['lr'] = 1e-3 * min(1, s / 200) * min(1, max(.05, (2 * HALF - s) / 1000))
        x = {k: torch.from_numpy(v) for k, v in w.collate([scene(R, order, int(s > HALF)) for _ in range(64)]).items()}
        loss = loss_fn(m(x), x); opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step()
        if time.time() - last > 60: last = time.time(); print(f'  ping {time.strftime("%H:%M:%S")} {order} {rep} step {s} loss {loss.item():.3f}', flush=True)
        if s % 250 == 0:
            e = exam(m); hist.append(dict(step=s, **e)); f = lambda a: ' '.join(f'{100 * v:.0f}' for v in a)
            print(order, rep, s, f'{time.time() - t0:.0f}s', '| '.join(f'{k}: {f(v)} ' for k, v in e.items()), flush=True)
    f = f'{out}/order_{order}_r{rep}'; json.dump(dict(order=order, rep=rep, hist=hist), open(f + '.json', 'w'), indent=1)
    torch.save(dict(model=m.state_dict(), kind=order + '-songs', rep=rep), f + '.pt')

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('order', choices=ORDERS); a.add_argument('rep', type=int); a.add_argument('--out', default='runs/order1')
    a = a.parse_args(); os.makedirs(a.out, exist_ok=True); main(a.order, a.rep, a.out)
