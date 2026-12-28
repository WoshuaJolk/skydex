"""Uncertainties from fake spectra with the found orbit; and fits with the published swings forced"""
from fit import *
import fit,orb
TRU=[80.7,87.3,.004,.004,.378,0.]
_t=like(full(TRU),out=True)[1]
def fake(s):
    g=np.random.default_rng(s);z=np.array(TRU);p=full(z);v1,v2=vels(p);y=np.zeros_like(Y)
    for k in range(len(T)):
        o=OK[k];(i1,f1),(i2,f2)=lin(v1[k]),lin(v2[k]);h=lambda i,f:_t[i[o]]*(1-f[o])+_t[i[o]+1]*f[o];y[k][o]=(1-p[5])*h(i1,f1)+p[5]*h(i2,f2)+g.normal(size=o.sum())*E0[k][o]*.86
    orb.Y=y;return run(('fake',np.arange(len(T)),Z0*np.array([.98,1.06,1,1,.9,1]),330))
def forced(m):
    s=(m/1.033)**(1/3)      # swings scaled together, round orbit; light share and clock free
    f=lambda z:like(full([80.7*s,87.3*s,1e-6,0,z[0],z[1]])) if .1<z[0]<.9 else 1e7
    r=min((minimize(f,[.38,t],method='Nelder-Mead',options=dict(maxfev=60,initial_simplex=[[.38,t],[.41,t],[.38,t+15]])) for t in(-8,8)),key=lambda r:r.fun);return m,r.fun
if __name__=='__main__':
    with mp.Pool(8) as q:b=q.map(forced,[.9,.95,.989,1.01,1.03,1.05,1.07,1.12],chunksize=1)     # own pool: fake() overwrites the data of its worker
    with mp.Pool(10) as q:a=q.map(fake,range(20),chunksize=1)
    M=np.array([r[3] for r in a]);X=np.array([r[2] for r in a])
    v=min(x[1] for x in b)
    for m,c in b:print('heavier star forced to %.3f: chi2 %+.1f'%(m,c-v))
    e=np.hypot(X[:,2],X[:,3]);print('20 fakes: true masses %.3f %.3f; found mean %.3f %.3f scatter %.3f %.3f; K scatter %.2f %.2f; e up to %.3f; light2 scatter %.3f'%(*mass(TRU),*M.mean(0),*M.std(0,ddof=1),*X[:,:2].std(0,ddof=1),e.max(),X[:,4].std(ddof=1)))
