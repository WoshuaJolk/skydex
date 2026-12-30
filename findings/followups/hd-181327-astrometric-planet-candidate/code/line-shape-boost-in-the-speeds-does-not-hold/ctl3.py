# shuffled nights and planted planets. run: ctl.py g|h plain|shape seed n
import sys,json; H,MD,SD,NN=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); DROP=1; sys.argv=['x',H]
from odds import *
if DROP: k_=np.arange(len(t))>1; t,v,s,B,post=[a[k_] for a in(t,v,s,B,post)]
rng=np.random.default_rng(SD); C,K,q=curves(PO,t,9000); D=C[:5000]; b=MD=='shape'; nul=[];pla=[]
def one(v,B,s): return odds(v,D,mat(post,B if b else None),s)[0]
for i in range(NN):
    k=np.arange(len(t))
    for G in(0,1): j=np.where(post==G)[0]; k[j]=rng.permutation(j)
    nul.append(one(v[k],B[k],s[k])); pla.append(one(v[k]+C[5000+rng.integers(4000)],B[k],s[k]))
json.dump(dict(real=one(v,B,s),nul=nul,pla=pla),open(f'no3_{H}_{MD}_{SD}.json','w'))
