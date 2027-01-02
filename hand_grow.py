"""Grow a network around a fixed hand, then help it to name blocks. Exploratory.

  python hand_grow.py BELL.pt WIRING NAMES REPLICATE [--part]

BELL.pt is a network from hand_world.py. It is never changed again. A new, untrained network of the same size is
added. All wirings have the same new parts; they differ in what those can hear.
  deaf     the new part meets the world directly and hears nothing of the hand
  ontop    the new part hears only the hand, and nothing of the world directly (seeing THROUGH the hand)
  tint     it meets the world, and the hand's states are added to its own at each level
  listen   it meets the world, and its attention at each level can also turn to the hand's states, or to nothing
  listen+  as listen, and the hand's own expectation of the next word is added to the new part's
NAMES: what the five blocks of a line are called, from the end at which the learner starts.
  count    one two three four five        odd      three one four five two       new      five words no hand has
Help. At each block the learner tries a name. Only if it is wrong does the parent say the right one, and only then
does the learner change. --part: help is given at the first three blocks only.
Mixed in is another task, which the hand knows nothing of: single things of four sorts, each sort with its name.
It shows whether the learner can still see when the hand is muted."""
import argparse, json, os, random, time
import torch, torch.nn as nn, torch.nn.functional as F
import row_world as w, hand_world as h
from row_model import RowLearner

WIRINGS = ('deaf', 'ontop', 'tint', 'listen', 'listen+')
NAMES = dict(count=[1, 2, 3, 4, 5], odd=[3, 1, 4, 5, 2], new=[w.NNUM + 1 + i for i in range(5)])
S = random.Random('sorts'); SORTS = [h.vec(S) for _ in range(4)]; SORT_NAME = [w.NNUM + 9 + i for i in range(4)]

class Layer(nn.Module):
    def __init__(s, d, heads):
        super().__init__(); s.heads = heads; s.n1, s.n2, s.nb = nn.LayerNorm(d), nn.LayerNorm(d), nn.LayerNorm(d)
        s.q, s.kv, s.kvb, s.add, s.out = nn.Linear(d, d), nn.Linear(d, 2 * d), nn.Linear(d, 2 * d), nn.Linear(d, d), nn.Linear(d, d)
        s.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.ReLU(), nn.Linear(4 * d, d))
    def forward(s, x, bell, wiring):
        n, L, d = x.shape; split = lambda t: t.view(n, -1, s.heads, d // s.heads).transpose(1, 2)
        if wiring == 'tint': x = x + s.add(s.nb(bell))
        y = s.n1(x); k, v = s.kv(y).chunk(2, -1); mask = torch.ones(L, L, dtype=torch.bool).tril()
        if wiring.startswith('listen'):                                        # also the hand's past, and a place with nothing in it
            kb, vb = s.kvb(s.nb(bell)).chunk(2, -1); z = torch.zeros(n, 1, d)
            k, v = torch.cat([k, kb, z], 1), torch.cat([v, vb, z], 1); mask = torch.cat([mask, mask, torch.ones(L, 1, dtype=torch.bool)], 1)
        a = F.scaled_dot_product_attention(split(s.q(y)), split(k), split(v), attn_mask=mask)
        x = x + s.out(a.transpose(1, 2).reshape(n, L, d)); return x + s.mlp(s.n2(x))

class Grown(nn.Module):
    def __init__(s, bell, wiring, d=64):
        super().__init__(); s.bell, s.wiring, s.muted = bell.eval().requires_grad_(False), wiring, False
        s.pos = nn.Parameter(.02 * torch.randn(w.MAXLEN, d)); s.look = nn.Linear(w.D, d); s.top = nn.Linear(d, d)
        s.emb = nn.ModuleDict(dict(word=nn.Embedding(w.NW, d), move=nn.Embedding(w.NM, d), care=nn.Embedding(w.NC, d)))
        s.layers = nn.ModuleList([Layer(d, 4) for _ in range(2)]); s.norm, s.say = nn.LayerNorm(d), nn.Linear(d, w.NW)
        nn.init.zeros_(s.say.weight); nn.init.zeros_(s.say.bias)               # at first the new part has nothing to say
    def forward(s, x):
        """What to call the thing just touched: a score for each word but silence, at every moment."""
        L = x['word'].shape[1]
        with torch.no_grad():
            b = s.bell; z = b.pos[:L] + b.look(x['look']) + sum(e(x[k]) for k, e in b.emb.items()); z1 = b.tr[0](z); z2 = b.norm(b.tr[1](z1)); voice = b.head['word'](z2)
            if s.muted: z1, z2, voice = 0 * z1, 0 * z2, 0 * voice
        y = s.pos[:L] + (s.top(z2) if s.wiring == 'ontop' else s.look(x['look']) + sum(e(x[k]) for k, e in s.emb.items()))
        for layer, heard in zip(s.layers, (z1, z2)): y = layer(y, heard, s.wiring)
        return (s.say(s.norm(y)) + (voice if s.wiring == 'listen+' else 0))[..., 1:]

def blocks(R, path):
    return h.meet(R, 'blocks in a line', path, False)
def sorts(R):
    e = w.Episode(R); ks = [R.randrange(4) for _ in range(3)]
    for j, k in enumerate(ks): e.vec[j] = torch.tensor([a + .5 * b for a, b in zip(SORTS[k], h.vec(R))]).numpy(); h.touch(e, j, 'jump')
    return e, [SORT_NAME[k] for k in ks]
def batch(eps): return {k: torch.from_numpy(v) for k, v in w.collate(eps).items()}

def lesson(m, opt, x, want, helped):
    """want: the right word at each touch. Returns how many tries were helped. Touch j is at moment 2j."""
    n, T = want.shape; wrong = torch.zeros(n, T, dtype=torch.bool)
    with torch.no_grad():
        for j in range(helped):
            wrong[:, j] = m(x)[:, 2 * j].argmax(-1) + 1 != want[:, j]
            x['word'][:, 2 * j + 1] = torch.where(wrong[:, j], want[:, j], 0); x['care'][:, 2 * j + 1] = torch.where(wrong[:, j], w.CARE_ZERO, w.CARE_NONE)
    if wrong.any():
        loss = F.cross_entropy(m(x)[:, 0:2 * T:2][wrong], want[wrong] - 1); opt.zero_grad(); loss.backward()
        nn.utils.clip_grad_norm_([p for p in m.parameters() if p.requires_grad], 1.); opt.step()
    return int(wrong.sum())

@torch.no_grad()
def score(m, x, want): return (m(x)[:, 0:2 * want.shape[1]:2].argmax(-1) + 1 == want).float().mean(0).tolist()

def main(bell, wiring, names, rep, part, steps, out):
    torch.set_num_threads(1); torch.manual_seed(rep); t0 = last = time.time(); R = random.Random(f'{rep}-grow'); N = NAMES[names]
    b = RowLearner(d=64, layers=2, heads=4); b.load_state_dict(torch.load(bell)['model']); m = Grown(b, wiring)
    opt = torch.optim.AdamW([p for p in m.parameters() if p.requires_grad], lr=1e-3, weight_decay=.01)
    T = random.Random('grow-test'); there, back = (0, 1, 2, 3, 4), (0, 1, 2, 3, 2, 1); want = lambda path, n: torch.tensor([[N[i] for i in path]] * n)
    X = {p: batch([blocks(T, p) for _ in range(200)]) for p in (there, back)}; st = [sorts(T) for _ in range(200)]; XS, WS = batch([e for e, _ in st]), torch.tensor([a for _, a in st])
    test = lambda: dict(there=score(m, X[there], want(there, 200)), back=score(m, X[back], want(back, 200)), sorts=sum(score(m, XS, WS)) / 3)
    hist = [dict(step=0, help=0, **test())]; total = 0; k = 3 if part else 5
    for s in range(1, steps + 1):
        total += lesson(m, opt, batch([blocks(R, there) for _ in range(8)]), want(there, 8), k)
        es = [sorts(R) for _ in range(8)]; lesson(m, opt, batch([e for e, _ in es]), torch.tensor([a for _, a in es]), 3)
        if s % 10 == 0: hist.append(dict(step=s, help=total, **test()))
        if time.time() - last > 60: last = time.time(); print('  ping', time.strftime('%H:%M:%S'), s, flush=True)
    m.muted = True; muted = test(); m.muted = False
    learned = next((x for x, y in zip(hist, hist[1:]) if min(sum(z['there'][:k]) / k for z in (x, y)) >= .95), None)
    tag = f'{os.path.basename(bell)[5:-3]}_{wiring}_{names}{"_part" if part else ""}_r{rep}'
    json.dump(dict(bell=bell, wiring=wiring, names=names, rep=rep, part=part, hist=hist, muted=muted, learned=learned), open(f'{out}/{tag}.json', 'w'))
    f = lambda a: ' '.join(f'{100 * x:.0f}' for x in a); e = hist[-1]
    print(tag, f'{time.time() - t0:.0f}s | help until learned', learned and learned['help'], '| start', f(hist[0]['there']), '| end', f(e['there']), '| back', f(e['back']), f'| sorts {100 * e["sorts"]:.0f} | muted: there', f(muted['there']), f'sorts {100 * muted["sorts"]:.0f}')

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('bell'); a.add_argument('wiring', choices=WIRINGS); a.add_argument('names', choices=NAMES); a.add_argument('rep', type=int)
    a.add_argument('--part', action='store_true'); a.add_argument('--steps', type=int, default=300); a.add_argument('--out', default='runs/grow1')
    a = a.parse_args(); os.makedirs(a.out, exist_ok=True); main(a.bell, a.wiring, a.names, a.rep, a.part, a.steps, a.out)
