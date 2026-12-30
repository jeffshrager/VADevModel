"""Where does "next" fail? Score the full-language learners by how the asked-about pair was walked,
and by whether the answer is at least one of the two neighbours."""
import sys,random,torch
sys.path.insert(0,'.')
import row_world as w
from row_model import RowLearner
torch.set_num_threads(2); rep=sys.argv[1]
m=RowLearner(); m.load_state_dict(torch.load(f'runs/naming/stage1_{rep}.pt')); m.eval()
R=random.Random('next'); eps=[w.probe(R,'neighbour')[0] for _ in range(3000)]
x={k:torch.from_numpy(v) for k,v in w.collate(eps).items()}
with torch.no_grad(): p=torch.cat([m({k:v[i:i+250] for k,v in x.items()})['word'].argmax(-1) for i in range(0,3000,250)])
T={}
for i,e in enumerate(eps):
    q=e.q[-1]; r=w.Reading(e); a=p[i,q['pos']-1].item(); o=r.name.get(q['asked'][-1]); 
    nb={r.byobj.get(z) for z in (r.right.get(o),r.left.get(o))}
    other=w.M['other-row'] in e.move; rem=w.M['remove'] in e.move
    ways={w.MOVES[mv] for mv,wd in zip(e.move[:q['pos']],e.word) if w.MOVES[mv] in('left','right') and w.is_name(wd)}
    offs=sum(c not in(0,1,w.CARE_ZERO) for c in e.care)
    for k in ('all','two rows' if other else 'removed' if rem else 'plain row, pieces walked '+('same way' if len(ways)==1 else 'opposite ways'),'names all in place' if offs==0 else 'off-gaze names 1-3' if offs<4 else 'off-gaze names 4+'):
        t=T.setdefault(k,[0,0,0]); t[0]+=1; t[1]+=a in q['ok']; t[2]+=a in nb or a in q['ok']
for k,(n,h,b) in sorted(T.items()): print(f'{rep} {k:42s} n={n:4d} right {h/n:.2f}  either neighbour {b/n:.2f}')
