"""One difficulty at a time. Reports accuracy on the first question of 400 scenes.
 recall   : naming, mixing name-at-once, object kept in view, and recalled after a delay (tested on delay)
 oneway   : row walked once left to right, all named in place, "next X?" always rightward
 bothways : same walk, but the caregiver shows a direction first and "next" follows it
 pieces   : bothways, with the row seen as two fragments"""
import sys,random,time,torch
sys.path.insert(0,'.')
import row_world as w, row_run as rr
from row_model import RowLearner, loss_fn
v=sys.argv[1]; torch.set_num_threads(1); torch.manual_seed(1); W=w.W; Z=w.CARE_ZERO
def recall(R,test=False):
    e=w.Episode(R); obs=[('b',i) for i in range(R.randrange(3,7))]; name=dict(zip(obs,w.names_for(R,len(obs))))
    for o in obs: e.step(o,'follow',name[o],Z)
    for _ in range(6):
        o=R.choice(obs); k=2 if test else R.randrange(3); e.step(o,'follow',W['this'],Z)
        e.ask([] if k==0 else [W['is']],[name[o]],'naming',o if k==1 else None)
    return e
def row(R,test=False):
    e=w.Episode(R); n=R.randrange(5,9); r=[('r',i) for i in range(n)]; name=dict(zip(r,w.names_for(R,n)))
    if v=='pieces':
        c=R.randrange(1,n-1); fr=[r[:c+1],r[c:]]; R.shuffle(fr)
        for f in fr:
            way=R.choice(['left','right'])
            for i,o in enumerate(f if way=='right' else f[::-1]): e.step(o,way if i else 'jump',name[o],Z)
    else:
        for i,o in enumerate(r): e.step(o,'right' if i else 'jump',name[o],Z)
    order=r if v=='oneway' or R.random()<.5 else r[::-1]
    if v!='oneway': w.show_direction(e,order)
    for _ in range(6): w.ask_neighbour(e,order,name)
    return e
make=recall if v=='recall' else row
arr=lambda eps:{k:torch.from_numpy(a) for k,a in w.collate(eps).items()}
m=RowLearner(); opt=torch.optim.AdamW(m.parameters(),lr=1e-3,weight_decay=.01)
T=random.Random('test'); test=[make(T,True) for _ in range(400)]; x0=arr(test); R=random.Random('p'); ping=rr.Ping(v); t0=time.time(); s=0
while time.time()-t0<float(sys.argv[2]):
    if s%200==0:
        with torch.no_grad(): p=m(x0)['word'].argmax(-1)
        print(v,s,f'{time.time()-t0:.0f}s {sum(p[i,e.q[0]["pos"]-1].item() in e.q[0]["ok"] for i,e in enumerate(test))/400:.2f}',flush=True)
    for g in opt.param_groups: g['lr']=1e-3*min(1,(s+1)/200)
    x=arr([make(R) for _ in range(64)]); l=loss_fn(m(x),x); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(),1.); opt.step(); s+=1; ping(f'step {s} loss {l.item():.3f}')
