# several possible corrections, real nights and shuffles. run: many.py g|h seed n
import sys,json; H,SD,NN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); sys.argv=['x',H]
from odds import *
W_=1/er**2; I={k:np.array([(W_[N==n]*f(c)[sel][N==n]).sum()/W_[N==n].sum() for n in un]) for k,c in dict(bis='ccf_bispan',fwhm='ccf_fwhm',contrast='ccf_contrast',halpha='spectro_halpha',rhk='spectro_rhk').items()}
Zs={k:(x-x.mean())/x.std()*25-30 for k,x in I.items()}; C=curves(PO,t,5000)[0]; ks=[None]+list(I)
def go(v,s,Q): return [odds(v,C,mat(post,None if k is None else Q[k]),s)[0] for k in ks]
rng=np.random.default_rng(SD); R=[]
for i in range(NN):
    k=np.arange(len(t))
    for G in(0,1): j=np.where(post==G)[0]; k[j]=rng.permutation(j)
    R.append(go(v[k],s[k],{a:b[k] for a,b in Zs.items()}))
json.dump(dict(ks=['none']+ks[1:],real=go(v,s,Zs),R=R),open(f'many_{H}_{SD}.json','w'))
