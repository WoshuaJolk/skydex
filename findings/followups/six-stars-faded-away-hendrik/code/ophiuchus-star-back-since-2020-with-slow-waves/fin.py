"""Ophiuchus star: colour, waves, quick changes and limit on a period, from ZTF alerts (their reference image was made while the star was gone)"""
import numpy as np,pandas as pd
from astropy.timeseries import LombScargle as LS
rng=np.random.default_rng(4);q=pd.read_csv('alerts.csv').drop_duplicates(['mjd','b']).sort_values('mjd');q['y']=2000+(q.mjd-51544.5)/365.25
S={2020:(2020,2020.9),2021:(2021,2021.9),2022:(2022,2022.9),'2023':(2023,2023.9),2024:(2024,2024.9),2025:(2025,2025.9),2026:(2026,2026.95)}
print('year | r n, median | g n, median | g-r');C=[]
for n,(a,b) in S.items():
    k=q[q.y.between(a,b)];r,g=k[k.b==2].m,k[k.b==1].m;er,eg=1.25*r.std()/len(r)**.5,1.25*g.std()/len(g)**.5;C.append((r.median(),g.median(),er,eg));print(n,'| %d %.3f+-%.3f | %d %.3f+-%.3f | %.3f+-%.3f'%(len(r),r.median(),er,len(g),g.median(),eg,g.median()-r.median(),np.hypot(er,eg)))
# colour slope from groups of 20 days, errors in both, bootstrap
q['k']=(q.mjd//20);a=q.groupby(['k','b']).m.agg(['median','size','std']).reset_index();a['e']=np.where(a.b==2,.13,.19)*1.25/a['size']**.5;R,G=[a[(a.b==b)&(a['size']>=3)].set_index('k') for b in(2,1)];i=R.index.intersection(G.index);x,y,ex,ey=R['median'][i].values,G['median'][i].values,R.e[i].values,G.e[i].values
from scipy.optimize import minimize_scalar
def slope(x,y,ex,ey):
    def c(s):w=1/(ey**2+(s*ex)**2+.03**2);z=y-s*x;return (w*(z-(w*z).sum()/w.sum())**2).sum()-np.log(w).sum()*1
    return minimize_scalar(c,bounds=(.2,4),method='bounded').x
s=slope(x,y,ex,ey);B=[slope(*(v[j] for v in(x,y,ex,ey))) for j in(rng.integers(0,len(x),len(x)) for _ in range(400))];print('slope dg/dr %.2f, 68%% range %.2f to %.2f, %d groups; normal dust 1.3 to 1.4'%(s,*np.percentile(B,[16,84]),len(x)))
# same-night changes in r
r=q[q.b==2];r=r.assign(n=r.mjd.astype(int));d=[];ee=[];dt=[]
for _,k in r.groupby('n'):
    if len(k)>1:
        m,e,t=k.m.values,k.e.values,k.mjd.values;d.append((m[-1]-m[0]));ee.append(np.hypot(e[0],e[-1]));dt.append(t[-1]-t[0])
d,ee,dt=map(np.array,(d,ee,dt));k=dt>.02;print('same night, r, pairs more than half an hour apart: %d, scatter %.3f mag, expected from errors %.3f; pairs closer than that %d, scatter %.3f, expected %.3f'%(k.sum(),d[k].std(),np.sqrt((ee[k]**2).mean()),(~k).sum(),d[~k].std(),np.sqrt((ee[~k]**2).mean())))
# limit on a period between 1 and 12 hours: made-up signals put in
def flat(q):
    o=np.full(len(q),np.nan)
    for b in(1,2):
        k=np.where(q.b==b)[0];t,m=q.mjd.values[k],q.m.values[k]
        for j,i in enumerate(k):
            s=(abs(t-t[j])<25)&(np.arange(len(t))!=j)
            if s.sum()>4:o[i]=m[j]-np.median(m[s])
    return o
q=q.reset_index(drop=True);q['d']=flat(q);q=q.dropna(subset=['d']);q=q[abs(q.d)<.6];t,d,e=q.mjd.values,q.d.values,np.hypot(q.e.values,.03);f=np.arange(2,24,1/(t.max()-t.min())/4);pw=LS(t,d,e).power(f);top=max(LS(t,(j:=rng.permutation(len(t)),d[j])[1],e[j]).power(f).max() for _ in range(10));print('best period in 1 to 12 h: %.4f h, power %.4f; best of 10 shuffled %.4f'%(24/f[pw.argmax()],pw.max(),top))
for A in(.03,.04,.05,.06):
    n=0
    for _ in range(40):
        f0=rng.uniform(4,20);z=d+A*np.sin(2*np.pi*(f0*t+rng.random()));ff=np.arange(f0-.01,f0+.01,2e-5);n+=LS(t,z,e).power(ff).max()>top
    print('  half-height %.2f mag: found %d of 40'%(A,n))
# plot
import json
a=q0=pd.read_csv('alerts.csv').drop_duplicates(['mjd','b']);Y=lambda t:round(2000+(t-51544.5)/365.25,3)
P={}
for b,m0 in((2,C[2][0]),(1,C[2][1])):
    k=a[a.b==b];k=k.assign(n=k.mjd//10);w=k.groupby('n').agg(t=('mjd','mean'),m=('m','median'),c=('m','size'));w=w[w.c>=3];P[str(b)]=[[Y(t),round(10**(.4*(m0-m)),3)] for t,m in zip(w.t,w.m)]
g=pd.read_csv('e_gaia.csv').query('star=="oph"');P['gaia']=[[Y(t),round(10**(.4*(19.42-m)),3)] for t,m in zip(g.mjd,g.g_mag)];P['img']=json.load(open('img.json'));json.dump(P,open('plot.json','w'))
