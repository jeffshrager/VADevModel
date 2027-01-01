"""Do the numbers a learner gives for one row hang together, whatever its view? python row_together.py LEARNER.pt

A view may be odd and still coherent: one that always gives the last two objects the same number, say. So this
makes no reference to right answers. Every object of a row is asked about separately. We report how often two
rows alike in length and removal are given the identical whole pattern of numbers, and how often that would
happen if the answers for different objects had nothing to do with each other (answers exchanged between rows)."""
import sys,random,torch
from collections import Counter
import row_world as w, row_coherence as c
from row_model import RowLearner
from row_run import answers
torch.set_num_threads(1)
m=RowLearner(); m.load_state_dict(torch.load(sys.argv[1])['model']); m.eval()
pair=lambda A:100*sum(k*(k-1) for k in Counter(A).values())/(len(A)*(len(A)-1))
o=[]
for n,r in ((7,None),(9,5)):
    R=random.Random(f'hang{n}{r}'); S=[]
    while len(S)<300:
        es,q=c.scene(R,n,r is not None)
        if q==r: S.append(es)
    f=iter(answers(m,[e for es in S for e in es])); A=[tuple(next(f)[0] for _ in es) for es in S]
    sh=sorted(pair(list(zip(*[R.sample(z,len(z)) for z in zip(*A)]))) for _ in range(200))
    o.append(f'n={n} removed={r}: same whole pattern {pair(A):.1f}%, if unrelated {sh[100]:.1f}% (95% range {sh[5]:.1f}-{sh[194]:.1f}), distinct patterns {len(set(A))}')
print(sys.argv[1],*o,sep='\n   ')
