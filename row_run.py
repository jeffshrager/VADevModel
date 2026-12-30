"""Train one learner in one condition and test it at regular snapshots.

  python row_run.py CONDITION REPLICATE STEPS [--out runs/main]

A replicate has its own experience and its own starting network, both set by REPLICATE.
Test items are fixed per replicate and shared by all conditions, so conditions are compared
on identical items."""
import argparse, json, os, random, time
import torch, torch.nn as nn
import row_world as w
from row_model import RowLearner, loss_fn

BATCH = 64
# name: (test, options). 'stated'/'shown' versions are made of everything in COUNT.
SKILLS = {k: (k, {}) for k in ('neighbour', 'beside', 'naming', 'naming-delayed', 'recite', 'more', 'events-position', 'events-distance')}
COUNT = {'position': ('position', {}), 'distance': ('distance', {}), 'reversal': ('reversal', {}),
         'removed': ('removed', {}), 'removed-before': ('removed-before', {}),
         'position-long': ('position', dict(length=8)), 'distance-long': ('distance', dict(length=8)),
         'reversal-long': ('reversal', dict(length=8)), 'removed-long': ('removed', dict(length=8)),
         'position-early': ('position', dict(early=True)), 'distance-early': ('distance', dict(early=True)),
         'beside-counted': ('beside-counted', {}), 'scope': ('scope', {})}
WORDING = {'bare': ('bare', {}), 'not': ('not', {})}


class Ping:
    """A keep-alive line at most once every `gap` seconds. Called from the working loops, not from
    a timer, so if the run hangs the pings stop."""
    def __init__(s, label, gap=60):
        s.label, s.gap, s.t0 = label, gap, time.time(); s.last = s.t0
    def __call__(s, *what):
        now = time.time()
        if now - s.last >= s.gap:
            s.last = now; print('  ping', time.strftime('%H:%M:%S'), s.label, f'{now - s.t0:.0f}s', *what, flush=True)


def make_tests(rep, split, n):
    out = {}
    def add(name, test, kw):
        R = random.Random(f'{rep}-{name}')
        out[name] = [w.probe(R, test, **kw) for _ in range(n)]
    for k, (t, kw) in SKILLS.items(): add(k, t, dict(kw, split=split))
    for sig in ('stated', 'shown'):
        for k, (t, kw) in COUNT.items(): add(f'{k}/{sig}', t, dict(kw, signal=sig))
        if split: add(f'distance-listwords/{sig}', 'distance', dict(signal=sig, split=True))
    for k, (t, kw) in WORDING.items(): add(k, t, kw)
    return out


@torch.no_grad()
def answers(model, eps):
    """Predicted word and total weight on numerals, at the answer to each episode's last question."""
    words, mass = [], []
    order = sorted(range(len(eps)), key=lambda i: len(eps[i].word))
    res = [None] * len(eps)
    for i in range(0, len(eps), 256):
        ix = order[i:i + 256]
        x = {k: torch.from_numpy(v) for k, v in w.collate([eps[j] for j in ix]).items()}
        at = torch.tensor([eps[j].q[-1]['pos'] - 1 for j in ix])
        p = model(x)['word'][torch.arange(len(ix)), at].softmax(-1)
        for j, a, m in zip(ix, p.argmax(-1).tolist(), p[:, 1:w.NNUM + 1].sum(-1).tolist()): res[j] = (a, m)
    return res


def evaluate(model, tests, ping=lambda *a: None):
    model.eval(); out = {}
    for name, items in tests.items():
        ping('testing', name)
        flat = [e for it in items for e in it]
        res = iter(answers(model, flat)); right, mass, stale = 0, 0., 0
        for it in items:
            rs = [next(res) for _ in it]
            right += all(a in e.q[-1]['ok'] for (a, _), e in zip(rs, it))   # reversal needs both ends
            mass += rs[0][1]; stale += rs[0][0] == it[0].q[-1].get('was')
        out[name] = right / len(items)
        if name in ('not', 'bare') or name.startswith(('scope', 'position/')): out[name + ':numeral'] = mass / len(items)
        if name.startswith('removed'): out[name + ':old-number'] = stale / len(items)
    model.train(); return out


def run(cond, rep, steps, n_test=300, snaps=20, final=1000, log=print, gap=60):
    torch.manual_seed(rep); R = random.Random(f'{rep}-experience')
    m = RowLearner(); hist = []; split = cond == 'events-split'
    tests = make_tests(rep, split, n_test)
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=0.01)
    sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / 200) * max(0.05, 1 - s / steps))
    ping = Ping(f'{cond} {rep}', gap)
    t0 = time.time(); first = int(w.STAGE1_SHARE * steps); every = max(1, steps // snaps)
    for s in range(steps + 1):
        if s == steps: tests = make_tests(f'{rep}-final', split, final)
        if s % every == 0 or s == steps:
            hist.append(dict(step=s, secs=time.time() - t0, **evaluate(m, tests, ping)))
            h = hist[-1]; log(cond, rep, s, f"{h['secs']:.0f}s", *(f'{k}={h[k]:.2f}' for k in
                ('neighbour', 'recite', 'events-position', 'events-distance', 'position/stated', 'distance/stated', 'reversal/stated', 'removed/stated')), flush=True)
        if s == steps: break
        stage = 'mix' if cond == 'mixed-language' else 1 if s < first else 2
        x = {k: torch.from_numpy(v) for k, v in w.collate([w.training_episode(R, cond, stage) for _ in range(BATCH)]).items()}
        loss = loss_fn(m(x), x)
        opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.); opt.step(); sch.step()
        ping(f'step {s + 1}/{steps} loss {loss.item():.3f}')
    return hist, m


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('cond', choices=w.CONDITIONS); a.add_argument('rep', type=int); a.add_argument('steps', type=int)
    a.add_argument('--out', default='runs/pilot'); a.add_argument('--n', type=int, default=300)
    a.add_argument('--final', type=int, default=1000)
    a.add_argument('--ping', type=float, default=60, help='seconds between keep-alive lines')
    a = a.parse_args(); torch.set_num_threads(1); os.makedirs(a.out, exist_ok=True)
    hist, m = run(a.cond, a.rep, a.steps, a.n, final=a.final, gap=a.ping)
    f = f'{a.out}/{a.cond}_r{a.rep}_s{a.steps}'
    json.dump(dict(cond=a.cond, rep=a.rep, steps=a.steps, params=sum(p.numel() for p in m.parameters()), hist=hist), open(f + '.json', 'w'))
    torch.save(m.state_dict(), f + '.pt')
