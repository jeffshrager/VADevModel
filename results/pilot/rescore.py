"""Rescore the pilot learners with the corrected (both ends) distance test, and check naming.
Run from the project root; needs the saved models in runs/pilot."""
import sys, random, json, torch
sys.path.insert(0, '.')
import row_world as w, row_run as rr
from row_model import RowLearner
torch.set_num_threads(2); f = sys.argv[1]
m = RowLearner(); m.load_state_dict(torch.load(f'runs/pilot/{f}.pt')); m.eval(); out = {}
def items(t, **k):
    R = random.Random('rescore' + t); return [w.probe(R, t, **k) for _ in range(1000)]
tests = {f'{t}/{s}': items(t, signal=s) for t in ('position', 'distance', 'reversal', 'removed') for s in ('stated', 'shown')}
with torch.no_grad(): out = {k: v for k, v in rr.evaluate(m, tests).items() if ':' not in k}
eps = [i[0] for i in items('naming')]; hit = 0
x = {k: torch.from_numpy(v) for k, v in w.collate(eps).items()}
with torch.no_grad(): p = m(x)['word'][torch.arange(len(eps)), torch.tensor([e.q[-1]['pos'] - 1 for e in eps])]
for i, e in enumerate(eps):
    ns = sorted({t for t in e.word[:e.q[-1]['pos']] if w.is_name(t)}); hit += ns[p[i, ns].argmax()] in e.q[-1]['ok']
out['naming, among names in scene'] = hit / len(eps)
print(json.dumps({f: {k: round(v, 3) for k, v in out.items()}}))
