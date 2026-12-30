"""PMM v0: a micro perceptual-motor model. Does View Application emerge?

World. Every object has a LOOK (a noisy prototype of its kind) and a LEVEL (0-3),
seen once at the start. Each of 24 kinds ("schemas") fixes what every action does:
outcome = T[kind, action, level]. A caregiver may NAME an object or DEMONSTRATE
actions on it. The infant then acts and must predict what happens.

The only training signal is predicting outcomes. "Pretend" episodes: the caregiver treats an
object that looks like kind A as kind B, and outcomes follow B.
VA test: do so with kinds that never took part in any pretend episode.

Conditions
  separate : looks and caregiver cues never occur in the same episode
  together : they co-occur and always agree
  few      : together, plus pretend episodes using 4 kinds
  many     : together, plus the SAME NUMBER of pretend episodes using 18 kinds
Kinds 18-23 never appear in any pretend episode. In pretend training the view is always
given at the start, never midway.
"""
import sys, json, torch, torch.nn as nn, torch.nn.functional as F

NS, NA, NV, NO, D = 24, 6, 4, 10, 16
TRAIN_K, HELD_K = torch.arange(0, 18), torch.arange(18, 24)   # HELD_K never appear in pretend
FEW_K = torch.arange(0, 4)
NACT = 6
PAD, LOOK, WORD, CARE, RESULT, SELF = range(6)
import os
WORLD = int(os.environ.get('WORLD', 0))
g0 = torch.Generator().manual_seed(1234 + WORLD)   # objects and physics; one world per replicate
T = torch.randint(0, NO, (NS, NA, NV), generator=g0)
PROTO = torch.randn(NS, D, generator=g0)

def pick(kinds, n):
    return kinds[torch.randint(0, len(kinds), (n,))]

def episodes(n, visible=True, cue=True, pretend=False, cue_pos=0, kinds=torch.arange(NS),
             only_cued=False, cue_type=None, probe=None):
    """Returns step features + targets. probe: 'cued'/'other' fixes which object the
    first post-cue action is on."""
    r = torch.arange(n)
    look_k = torch.stack([pick(kinds, n), pick(kinds, n)], 1)
    look = PROTO[look_k] * float(visible) + 0.5 * torch.randn(n, 2, D)
    lev = torch.randint(0, NV, (n, 2))
    c = torch.randint(0, 2, (n,))
    act_k = look_k.clone()                         # kind that governs outcomes AFTER the cue
    if pretend:
        b = pick(kinds, n)
        while (m := b == look_k[r, c]).any():
            b[m] = pick(kinds, int(m.sum()))
        act_k[r, c] = b
    ct = torch.randint(0, 3, (n,)) if cue_type is None else torch.full((n,), cue_type)
    has_word = cue and (ct != 1); has_demo = cue and (ct != 0)
    S = dict(type=[], look=[], word=[], act=[], out=[], lev=[]); tgt = []
    z = torch.zeros(n, dtype=torch.long)
    def step(ty, obj=None, word=z, act=z, out=z, lv=z, target=None, on=None):
        on = torch.ones(n, dtype=torch.bool) if on is None else on
        S['type'].append(torch.where(on, ty, PAD))
        S['look'].append(look[r, obj] * on[:, None])
        for k, v in (('word', word), ('act', act), ('out', out), ('lev', lv)):
            S[k].append(v * on)
        tgt.append(torch.full((n,), -100) if target is None else torch.where(on, target, -100))
    def action(ty, obj, k, on=None):
        a = torch.randint(0, NA, (n,))
        o = T[k[r, obj], a, lev[r, obj]]
        step(ty, obj, act=a + 1, target=o, on=on)
        step(RESULT, obj, out=o + 1, on=on)
        return a
    for i in range(2):
        step(LOOK, z + i, lv=lev[:, i] + 1)
    info = {}
    for i in range(NACT + 1):
        if i == cue_pos:
            hw = has_word if torch.is_tensor(has_word) else torch.zeros(n, dtype=torch.bool)
            hd = has_demo if torch.is_tensor(has_demo) else torch.zeros(n, dtype=torch.bool)
            step(WORD, c, word=act_k[r, c] + 1, on=hw)
            for _ in range(2):
                action(CARE, c, act_k, on=hd)
        if i == NACT: break
        obj = c if only_cued else torch.randint(0, 2, (n,))
        if probe and i == cue_pos:
            obj = c if probe == 'cued' else 1 - c
            info['pos'] = len(tgt); info['obj'] = obj
        a = action(SELF, obj, look_k if i < cue_pos else act_k)
        if probe and i == cue_pos:
            info.update(a=a, lev=lev[r, obj], own=look_k[r, obj], view=act_k[r, c])
    return {k: torch.stack(v, 1) for k, v in S.items()}, torch.stack(tgt, 1), info

class PMM(nn.Module):
    def __init__(s, d=96, layers=3, heads=4):
        super().__init__()
        L = 2 + 5 + 2 * NACT
        s.pos = nn.Parameter(0.02 * torch.randn(L, d))
        s.look = nn.Linear(D, d)
        s.emb = nn.ModuleDict(dict(kind_=nn.Embedding(6, d), word=nn.Embedding(NS + 1, d),
            act=nn.Embedding(NA + 1, d), out=nn.Embedding(NO + 1, d), lev=nn.Embedding(NV + 1, d)))
        lay = nn.TransformerEncoderLayer(d, heads, 4 * d, dropout=0., batch_first=True, norm_first=True)
        s.tr = nn.TransformerEncoder(lay, layers, enable_nested_tensor=False)
        s.head = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, NO))
        s.register_buffer('mask', torch.triu(torch.ones(L, L, dtype=torch.bool), 1))
    def forward(s, x):
        h = s.pos + s.look(x['look']) + sum(e(x['type' if k == 'kind_' else k]) for k, e in s.emb.items())
        return s.head(s.tr(h, mask=s.mask))

def cat(parts):
    return {k: torch.cat([p[0][k] for p in parts]) for k in parts[0][0]}, torch.cat([p[1] for p in parts])

def batch(cond, n=128):
    cp = int(torch.randint(0, 5, (1,)))
    if cond == 'separate':
        return cat([episodes(n // 2, cue=False), episodes(n // 2, visible=False, only_cued=True, cue_pos=0)])
    hid = episodes(n // 5, visible=False, only_cued=True, cue_pos=0)       # out of sight: words/demos alone
    m = n - n // 5
    if cond == 'together':
        return cat([hid, episodes(m, cue_pos=cp)])
    p = n // 4
    return cat([hid, episodes(m - p, cue_pos=cp), episodes(p, pretend=True, kinds=FEW_K if cond == 'few' else TRAIN_K, cue_pos=0)])

@torch.no_grad()
def evaluate(model, n=400):
    model.eval(); res = {}
    x, t, i = episodes(n, cue=False, probe='cued')
    p = model(x)[torch.arange(n), i['pos']].argmax(-1)
    res['ordinary'] = (p == T[i['own'], i['a'], i['lev']]).float().mean().item()
    for kn, kinds in (('new', HELD_K), ('old', FEW_K)):
        for tn, cp in (('start', 0), ('mid', 3)):
            for cn, ct in (('word', 0), ('demo', 1)):
                for pr in ('cued', 'other'):
                    x, t, i = episodes(n, pretend=True, kinds=kinds, cue_pos=cp, cue_type=ct, probe=pr)
                    p = model(x)[torch.arange(n), i['pos']].argmax(-1)
                    ov, oo = T[i['view'], i['a'], i['lev']], T[i['own'], i['a'], i['lev']]
                    d = ov != oo                       # only probes where the two views disagree
                    res[f'{kn}/{tn}/{cn}/{pr}/view'] = (p == ov)[d].float().mean().item()
                    res[f'{kn}/{tn}/{cn}/{pr}/own'] = (p == oo)[d].float().mean().item()
    model.train(); return res

def run(cond, seed, steps):
    torch.manual_seed(seed); m = PMM(); log = []
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=0.01)
    sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / 200) * max(0.05, 1 - s / steps))
    for s in range(steps + 1):
        if s % (steps // 20) == 0:
            log.append(dict(step=s, **evaluate(m, 2000 if s == steps else 300)))
        x, t = batch(cond)
        loss = F.cross_entropy(m(x).flatten(0, 1), t.flatten())
        opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step(); sch.step()
    return log, m

if __name__ == '__main__':
    cond, seed, steps = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    torch.set_num_threads(1)
    log, m = run(cond, seed, steps)
    json.dump(log, open(f'log_{cond}_{seed}.json', 'w'))
    torch.save(m.state_dict(), f'm_{cond}_{seed}.pt')
    l = log[-1]; print(cond, seed, 'params', sum(p.numel() for p in m.parameters()))
    for k, v in l.items(): print(f'  {k:28s} {v:.2f}' if k != 'step' else '')
