"""The form of what is said of a never-led song: one word, on arrival? python numseq_form.py LEARNER.pt LED"""
import sys,torch,numseq_many as y
from numseq_aloud import aloud
from row_model import RowLearner
torch.set_num_threads(1); path=sys.argv[1]; m=RowLearner(d=64,layers=2,heads=4); m.load_state_dict(torch.load(path)['model']); m.eval()
K=int(sys.argv[2]); L=y.SONGS[:K]; pairs={(s[i],s[i+1]) for s in L for i in range(6)}; allp={(s[i],s[i+1]) for s in y.SONGS[:90] for i in range(6)}
n=w1=fl=fa=0; step=[0]*4; one=[0]*4
for s in y.SONGS[K:90]:
    if (s[2],s[3]) in pairs: continue
    for x in aloud(m,'blocks',3,N=20,n=7,words=s):
        n+=1
        for j in range(3,7): one[j-3]+= len(x[j])==1 and x[j][0][0]==1
        a=x[3]
        if a and a[0][1]!=s[3]: w1+=1; fl+=(s[2],a[0][1]) in pairs; fa+=a[0][1] in s
print(path.split('runs/')[-1],'| exactly one word, on arrival, at 4 5 6 7:',' '.join('%.0f'%(100*v/n) for v in one),f'| wrong 4th words: {w1}, of which follow the 3rd in some led song {100*fl/max(w1,1):.0f}%, come from elsewhere in the same song {100*fa/max(w1,1):.0f}%')
