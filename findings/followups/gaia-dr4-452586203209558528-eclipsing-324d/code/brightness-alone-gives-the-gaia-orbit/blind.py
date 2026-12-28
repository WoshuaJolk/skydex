"""Blind period search in ASAS-SN alone; and does half or a third of the period work?"""
import numpy as np,pandas as pd
D=pd.read_csv('asassn_images.csv');A=D[D.src.str.startswith('ASN')&(D.e<.06)];A=A.assign(k=np.floor(A.mjd-.2));n=A.groupby('k').agg(t=('mjd','mean'),r=('r','median'),e=('e','median'),n=('r','size'));t=n.t.values;s=np.maximum(n.e/np.sqrt(n.n),.012).values;r=np.clip(n.r.values,-.1,.6);w=1/s**2;print('nights',len(t))
def box(P,r,W=8.):
    x=(t%P);o=np.argsort(x);x=x[o];X=np.r_[x,x+P];a=np.r_[0,np.cumsum(np.tile((w*r)[o],2))];b=np.r_[0,np.cumsum(np.tile(w[o],2))];i=np.arange(len(x));j=np.searchsorted(X,x+W);g=(a[j]-a[i])/np.sqrt(b[j]-b[i]);return g.max()
f=np.arange(1/1500,1/60,8/4500/10/1.0*.1*.6);P=1/f;S=np.array([box(p,r) for p in P]);o=np.argsort(-S);pk=[]
for i in o:
    if all(abs(f[i]-f[k])>4e-5 for k in pk):pk.append(i)
    if len(pk)>7:break
print('periods tried',len(P));print([(round(P[i],2),round(S[i],1)) for i in pk])
g=np.random.default_rng(1);print('shuffled best',[round(max(box(p,q) for p in P[::4]),1) for q in [g.permutation(r) for _ in range(5)]])
for lab,q in(('P/2',161.91),('P/3',107.94),('P/4',80.955),('P',323.82)):
    for t0,nm in((58891.32,'A'),(58788.68,'B')):
        x=(t-t0+q/2)%q-q/2;m=abs(x)<2.5;print(lab,nm,'nights within 2.5 d',m.sum(),'of these dimmed >.15:',(r[m]>.15).sum(),'not dimmed (<.08):',(r[m]<.08).sum())
