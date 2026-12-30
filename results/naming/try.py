"""Language stage only: what gets look-to-name binding learned? A: more naming questions.
B: A plus simple naming scenes. C: B with looks made stronger."""
import sys,random,time,torch
sys.path.insert(0,'.')
import row_world as w, row_run as rr
from row_model import RowLearner, loss_fn
v=sys.argv[1]; steps=5000; torch.set_num_threads(1); torch.manual_seed(100); R=random.Random('100-x')
def show_and_ask(e,o,name):
    e.step(o,'follow',w.W['this'],w.CARE_ZERO); e.ask([w.W['is']],[name[o]],'naming')
def book(R):
    e=w.Episode(R); n=R.randrange(3,7); obs=[('b',i) for i in range(n)]; name=dict(zip(obs,w.names_for(R,n)))
    for o in obs: e.step(o,'follow',name[o],w.CARE_ZERO)
    for _ in range(6): show_and_ask(e,R.choice(obs),name)
    return e
def explore(R):
    e=w.ep_explore(R,nq=3)
    row=[o for o in e.vec]; # extra naming questions, using names given in the scene
    r=w.Reading(type('E',(),dict(q=[dict(pos=len(e.word),asked=[])],word=e.word,look=e.look,move=e.move,care=e.care))())
    objs=list(e.vec); seen={}
    for o in objs:
        i=r.ident(e.vec[o]); 
        if i in r.byobj: seen[o]=r.byobj[i]
    for _ in range(3): show_and_ask(e,R.choice(list(seen)),seen)
    return e
gain=3. if v=='C' else 1.
def make(R): return book(R) if v in 'BC' and R.random()<.3 else explore(R)
def arr(eps):
    x={k:torch.from_numpy(a) for k,a in w.collate(eps).items()}; return x
class G(RowLearner):
    def forward(s,x): return super().forward(dict(x,look=x['look']*gain))
m=G(); opt=torch.optim.AdamW(m.parameters(),lr=1e-3,weight_decay=.01)
def items(k):
    T=random.Random('t'+k); return [w.probe(T,k) for _ in range(300)]
tests={k:items(k) for k in('naming','neighbour','beside')}
assert all(len({tuple(i[0].word) for i in v})>250 for v in tests.values())   # items really differ
ping=rr.Ping(v)
for s in range(steps+1):
    if s%500==0: print(v,s,f'{time.time()-ping.t0:.0f}s',{k:round(a,2) for k,a in rr.evaluate(m,tests).items()},flush=True)
    for g in opt.param_groups: g['lr']=1e-3*min(1,(s+1)/200)
    x=arr([make(R) for _ in range(64)]); l=loss_fn(m(x),x); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(),1.); opt.step(); ping(f'step {s} loss {l.item():.3f}')

torch.save(m.state_dict(),f'runs/naming/{v}.pt')
