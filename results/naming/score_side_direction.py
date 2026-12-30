"""Wrong answers to "next"/"previous": wrong side, or wrong object altogether?"""
import sys,random,torch
sys.path.insert(0,'.')
import row_world as w
from row_model import RowLearner
torch.set_num_threads(1); tag=sys.argv[1]; N=3000
m=RowLearner(); m.load_state_dict(torch.load(f'runs/naming/direction_{tag}.pt')); m.eval()
R=random.Random('side'); eps=[w.probe(R,'neighbour')[0] for _ in range(N)]
x={k:torch.from_numpy(v) for k,v in w.collate(eps).items()}
with torch.no_grad(): p=torch.cat([m({k:v[i:i+250] for k,v in x.items()})['word'].argmax(-1) for i in range(0,N,250)])
word={v:k for k,v in w.W.items()}; T={}
for i,e in enumerate(eps):
    q=e.q[-1]; r=w.Reading(e); a=p[i,q['pos']-1].item(); o=r.name.get(q['asked'][-1])
    nb={r.byobj.get(z) for z in (r.right.get(o),r.left.get(o))}-{None}|set(q['ok'])
    end='two neighbours' if len(nb)==2 else 'one neighbour'
    scene='two rows' if w.M['other-row'] in e.move else 'removed' if w.M['remove'] in e.move else 'plain'
    for k in ('all',end,end+', '+scene,end+', '+word[q['asked'][0]]):
        t=T.setdefault(k,[0,0,0]); t[0]+=1; t[1]+=a in q['ok']; t[2]+=a in nb and a not in q['ok']
for k,(n,h,b) in sorted(T.items()): print(f'{tag:12s} {k:28s} n={n:4d} right {h/n:.2f} other side {b/n:.2f} elsewhere {1-(h+b)/n:.2f}')
