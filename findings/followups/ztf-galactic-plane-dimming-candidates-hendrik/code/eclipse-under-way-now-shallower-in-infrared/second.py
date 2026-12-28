"""Is there a shallow second eclipse near phase 0.545? r, G and RP together at all phases, orbit by orbit, and random test"""
import numpy as np,pandas as pd,json
from fit import shape,day
D=pd.read_csv('all_points.csv');J=json.load(open('fit.json'));T,P,wl,wr,q=J['x'][:5];D['x']=((D.t-T)/P%1)*P;D['orb']=np.floor((D.t-T)/P).astype(int);D=D[(D.x>25)&(D.x<P-25)]
# ZTF: remove season level (median per orbit half) is not done: levels are kept as they are
S=D[D.b.isin(['zr','G','RP'])].copy();S['e']=S.b.map({b:1.48*np.median(abs(k.m-k.m.median())) for b,k in S.groupby('b')})
def scan(S,cs):
    o=[]
    for c in cs:
        tot=0;r=[]
        for b,k in S.groupby('b'):
            u=k.x.values-c;w=abs(u)<45;sh=shape(u[w],wl,wr,q);m=k.m.values[w];
            if (sh>.3).sum()<2 or (sh==0).sum()<4:r.append((0,9));continue
            z=np.c_[sh,np.ones(w.sum())];C=np.linalg.inv(z.T@z);v=C@z.T@m;s=max(k.e.iloc[0],np.std(m-z@v));r.append((v[0],s*C[0,0]**.5))
        r=np.array(r);wt=1/r[:,1]**2;o.append(((r[:,0]*wt).sum()/wt.sum(),wt.sum()**-.5,*r.ravel()))
    return np.array(o)
cs=np.arange(40,P-40,2);o=scan(S,cs);z=o[:,0]/o[:,1];print('bands order',[b for b,_ in S.groupby('b')])
for i in np.argsort(-z)[:8]:print('phase %.3f depth %.3f sig %.1f'%(cs[i]/P,o[i,0],z[i]),o[i,2:].round(3))
print('most negative (brightenings)',[(round(cs[i]/P,3),round(o[i,0],3),round(z[i],1)) for i in np.argsort(z)[:4]],'rms of significance %.2f'%z.std())
for b in('zr','G','RP'):
    k=S[(S.b==b)&S.x.between(225,315)];print(b,[(int(a),int(c),round(m,3)) for a,c,m in sorted(zip(k.orb,k.x,k.m))])
