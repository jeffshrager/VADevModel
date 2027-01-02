"""Does one word color the whole setting, or only the next word? python numseq_setting.py LEARNER.pt ...

Attention is led along five things. At the first the parent says "one", or an ordinary name, or nothing, and then
only leads. The learner also predicts what it will see. Does "one" make it expect to see something more like a
finger? 0 = no more like skin than chance, 1 = as much as when looking at a real hand in silence."""
import random, sys, torch
import row_world as w, hand_world as h, numseq as q
from row_model import RowLearner

torch.set_num_threads(1); SKIN = torch.tensor(h.SKIN); SKIN = SKIN / SKIN.norm()

@torch.no_grad()
def skin(m, thing, said, N=400):
    """How far the look expected at each moment leans towards skin, at the moments before arriving at things 2 to 5."""
    R = random.Random('setting' + thing); S = [q.meet(R, thing, 0, n=5) for _ in range(N)]; name = [w.names_for(R, 1)[0] for _ in S]
    x = {k: torch.from_numpy(v) for k, v in w.collate([e for e, _, _ in S]).items()}
    for i in range(N): x['word'][i, 1] = {'one': 1, 'name': name[i], 'nothing': 0}[said]
    p = m(x); look = p['look'] @ SKIN; on = [p['move'].softmax(-1)[..., [w.M['left'], w.M['right'], w.M['jump']]].sum(-1)][0]
    return (torch.tensor([[float(look[i, a - 1]) for a in at[1:5]] for i, (_, at, _) in enumerate(S)]).mean(0),
            torch.tensor([[float(on[i, a - 1]) for a in at[1:5]] for i, (_, at, _) in enumerate(S)]).mean(0))

for path in sys.argv[1:]:
    m = RowLearner(d=64, layers=2, heads=4); m.load_state_dict(torch.load(path)['model']); m.eval(); full = skin(m, 'hand', 'nothing')[0]; print(path.split('/')[-1])
    for thing in ('blocks', 'known line'):
        for said in ('one', 'name', 'nothing'):
            l, o = skin(m, thing, said); print(f'   {thing:10} "{said}"'.ljust(26), 'skin-like:', ' '.join(f'{v:5.2f}' for v in (l / full).tolist()), '  attention moves on now:', ' '.join(f'{v:4.2f}' for v in o.tolist()))
