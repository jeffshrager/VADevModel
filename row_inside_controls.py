"""Controls for row_inside.py: python row_inside_controls.py REPLICATE"""
import sys,random,collections,torch
sys.path.insert(0,'.'); torch.set_num_threads(1)
import row_inside as x, row_world as w
from row_model import RowLearner
r=int(sys.argv[1]); m=RowLearner(); m.load_state_dict(torch.load(f'runs/pilot4/rows_r{r}_s36000.pt')['model']); m.eval()
def make(lab,row,**k): 
    R=random.Random(lab); return [x.item(R,row,R.choice((6,9,10)),**k) for _ in range(500)]
S={'beyond':make('B',True),'before':make('C',True,side='before'),'none':make('B',True,gone=False)}
print(f'== {r}: row; percent answering one less than the old number: removed before it / removed after it / nothing removed')
for sil in [None]+[(l,h) for l in range(4) for h in range(4)]:
    v={k:x.share(x.run(m,its,silence=sil),its,1) for k,its in S.items()}
    print('  ','whole' if sil is None else f'{sil[0]+1}.{sil[1]+1}  ',' / '.join(f'{v[k]:3.0f}' for k in S))
a=x.run(m,S['beyond']); c=collections.Counter(('num %+d'%(p-i[1]) if w.is_num(p) else 'not a number') for p,i in zip(a,S['beyond'])); print('  answers, relative to old number:',dict(c.most_common(8)))
# control: do the heads matter for a question about neighbours (no number involved)?
def nb(R):
    n=R.choice((6,9,10)); e=w.Episode(R); row=[('r',i) for i in range(n)]; name=dict(zip(row,w.names_for(R,n))); order=row if R.random()<.5 else row[::-1]
    w.explore_row(e,row,name); w.give_view(e,order,R.choice(['stated','shown'])); q=len(e.word); w.ask_neighbour(e,order,name)
    return e,next(iter(e.q[-1]['ok'])),0,q,None
its=[nb(random.Random(f'n{i}')) for i in range(400)]
print('  next/previous in the counted row, each head silenced:',f'whole {x.share(x.run(m,its),its,0):.0f} |',' '.join(f'{x.share(x.run(m,its,silence=(l,h)),its,0):.0f}' for l in range(4) for h in range(4)))
