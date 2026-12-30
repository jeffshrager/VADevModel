"""How to teach direction. longer: continue the saved mixed learner, nothing else changed.
shown: a new learner that sees "next" along the whole row (easy) or three times (medium)."""
import sys,random,time,torch
sys.path.insert(0,'.')
import row_world as w, row_run as rr
from row_model import RowLearner, loss_fn
rep=int(sys.argv[1]); steps=int(sys.argv[2]); plan=sys.argv[3]
level=lambda s: None; torch.set_num_threads(1); torch.manual_seed(rep); R=random.Random(f'{rep}-lang'); m=RowLearner()
if plan=='longer': m.load_state_dict(torch.load(f'runs/naming/levels_mixed_{rep}.pt')); R=random.Random(f'{rep}-lang-more')
else: w.SHOWN={1:9,2:3,3:1}
opt=torch.optim.AdamW(m.parameters(),lr=1e-3,weight_decay=.01)
def items(k):
    T=random.Random(f'{rep}-{k}'); return [w.probe(T,k) for _ in range(300)]
tests={k:items(k) for k in('naming','naming-delayed','neighbour','beside')}
ping=rr.Ping(str(rep)); t0=time.time()
for s in range(steps+1):
    if s%250==0: print(plan,rep,s,f'{time.time()-t0:.0f}s',{k:round(a,2) for k,a in rr.evaluate(m,tests,ping).items()},flush=True)
    for g in opt.param_groups: g['lr']=1e-3*min(1,(s+1)/200)*(1 if s<steps*.85 else .2)
    x={k:torch.from_numpy(a) for k,a in w.collate([w.training_episode(R,'rows',1,level(s)) for _ in range(64)]).items()}
    l=loss_fn(m(x),x); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(),1.); opt.step(); ping(f'step {s} loss {l.item():.3f}')
torch.save(m.state_dict(),f'runs/naming/direction_{plan}_{rep}.pt')
