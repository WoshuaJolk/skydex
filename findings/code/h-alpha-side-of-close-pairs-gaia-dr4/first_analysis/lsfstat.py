"""Statistics of the known-line-shape fits: instrument model out of fold, offsets, shuffles, halves, and the pair regression where a Marquart pair is known.  lsfstat.py OUT.csv NAME=FILE.jsonl ...
Units: E,N,b are for line height 1 (divide by A to get the shift of the line itself)."""
import sys,json,os; os.environ.setdefault('OMP_NUM_THREADS','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor as H
from stats import fit,pvals,halves
from pairfit import fitpair
R={};G={}
for q in sys.argv[2:]:
    n,f=q.split('=')
    if not os.path.exists(f): continue
    for l in open(f):
        r=json.loads(l)
        if 'd' in r and len(r['d'])>=20 and np.isfinite(r['d']).all(): R.setdefault(r['t'],r); G.setdefault(r['t'],set()).add(n)
ks=list(R); rng=np.random.default_rng(0); fo=rng.integers(0,5,len(ks)); X=[];y=[];w=[];g=[];F={}
for k,f in zip(ks,fo):
    r=R[k]; M=np.array(r['meta'],float); d=np.array(r['d']); q,wt=fit(d,np.array(r['e']),M[:,0]); z=d-q[1]*np.sin(M[:,0])-q[2]*np.cos(M[:,0]); z-=np.average(z,weights=wt); s=max(1.48*np.median(abs(z)),1e-3); o=np.ones(len(d)); F[k]=np.c_[M[:,1],M[:,5],M[:,2],M[:,3],M[:,6],M[:,4],o*np.clip(r['A'],-1,10),o*np.log(max(r['flux'],1))]
    X.append(F[k]); y.append(np.clip(z,-4*s,4*s)); w.append(o/s**2); g.append(o*f)
X,y,w,g=(np.concatenate(z) for z in (X,y,w,g)); w=np.minimum(w,np.percentile(w,95)); w/=w.mean(); C={}
for f in range(5):
    m=H(max_iter=250,learning_rate=.05,max_leaf_nodes=15,min_samples_leaf=80,l2_regularization=5.,random_state=0).fit(X[g!=f],y[g!=f],sample_weight=w[g!=f])
    for k,h in zip(ks,fo):
        if h==f: p=m.predict(F[k]); C[k]=p-np.median(p)
PP=pd.concat([pd.read_csv(f,dtype={'source_id':str}) for f in ('dl/partb.csv','dl/partb_ctl.csv')]); PP=PP[PP.cls.isin(['pair','near_floor'])].drop_duplicates('source_id').set_index('source_id'); L=[]
for k in ks:
    r=R[k]; d=np.array(r['d'])-C[k]; e=np.array(r['e']); M=np.array(r['meta'],float); q,wt=fit(d,e,M[:,0]); p=pvals(d,wt,M[:,0],M[:,4],q[0],50000 if q[0]>10 else 2000,rng); t=M[:,4]
    o=dict(id=k,group='+'.join(sorted(G[k])),A=r['A'],flux=r['flux'],n=len(d),E=q[1],N=q[2],err=((q[3]+q[4])/2)**.5,vE=q[3],vN=q[4],cEN=q[5],ch=q[0],p=p[0],pb=p[1],c_time=halves(d,wt,M[:,0],t<np.median(t)),c_tel=halves(d,wt,M[:,0],M[:,1]>.5))
    if k in PP.index:
        x=PP.loc[k]; b,sb,b2,sb2,_,n=fitpair(dict(r,d=list(d)),x); o.update(b=b,sb=sb,b2=b2,sb2=sb2,z=b/sb,z2=b2/sb2,q0=x.f/(1+x.f),rho=x.rho,pa=x.pa,g=x.g,bp_rp=x.bp_rp,ew=x.ew,ruwe=x.ruwe)
    L.append(o)
pd.DataFrame(L).to_csv(sys.argv[1],index=False); print(len(L),'stars')
