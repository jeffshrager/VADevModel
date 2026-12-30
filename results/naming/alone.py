"""Naming scenes alone: can the learner match looks at all?
 plain  : 3-6 objects shown and named, then "this [look] is ___"
 direct : the same, but the name follows the look at once ("this [look] ___")
 lowlr  : plain, learning rate 3e-4
 wide   : plain, looks have 64 numbers' worth of signal (scaled 3x)"""
import sys,random,time,torch
sys.path.insert(0,'.')
import row_world as w, row_run as rr
from row_model import RowLearner, loss_fn
v=sys.argv[1]; torch.set_num_threads(1); torch.manual_seed(1); R=random.Random('alone')
def book(R):
    e=w.Episode(R); n=R.randrange(3,7); obs=[('b',i) for i in range(n)]; name=dict(zip(obs,w.names_for(R,n)))
    for o in obs: e.step(o,'follow',name[o],w.CARE_ZERO)
    for _ in range(6):
        o=R.choice(obs); e.step(o,'follow',w.W['this'],w.CARE_ZERO); e.ask([] if v=='direct' else [w.W['is']],[name[o]],'naming')
    return e
gain=3. if v=='wide' else 1.
arr=lambda eps:{k:torch.from_numpy(a) for k,a in w.collate(eps).items()}
m=RowLearner(); opt=torch.optim.AdamW(m.parameters(),lr=3e-4 if v=='lowlr' else 1e-3,weight_decay=.01)
T=random.Random('test'); test=[book(T) for _ in range(400)]; ping=rr.Ping(v); t0=time.time(); s=0
def score():
    x=arr(test); x['look']=x['look']*gain; hit=0; ch=0
    with torch.no_grad(): p=m(x)['word']
    for i,e in enumerate(test):
        q=e.q[0]; ns=sorted({t for t in e.word[:q['pos']] if w.is_name(t)}); hit+=ns[p[i,q['pos']-1,ns].argmax()] in q['ok']; ch+=1/len(ns)
    return hit/len(test),ch/len(test)
while time.time()-t0<float(sys.argv[2]):
    if s%200==0: a,c=score(); print(v,s,f'{time.time()-t0:.0f}s first-question naming {a:.2f} (chance {c:.2f})',flush=True)
    for g in opt.param_groups: g['lr']=(3e-4 if v=='lowlr' else 1e-3)*min(1,(s+1)/200)
    x=arr([book(R) for _ in range(64)]); y=dict(x,look=x['look']*gain); l=loss_fn(m(y),x); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(),1.); opt.step(); s+=1; ping(f'step {s} loss {l.item():.3f}')
