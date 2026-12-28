"""Is the repeat of the dips real? Different ways to remove the slow wave (also none, and at wrong periods), different cuts, halves, and a test on curves with the same wave but shuffled dips"""
import pandas as pd,numpy as np
P=4.7520;d=pd.read_csv('tess_ffi_hourly.csv');rng=np.random.default_rng(5);st_=1/12
def raw(s):
    y=d[d.sector==s].sort_values('mjd');y=y[y.background<y.background.median()*2.5];return y.mjd.values,y.relative_flux.values
def wave(t,f,Pw,nh=2):
    A=np.c_[tuple(g(2*np.pi*k*t/Pw) for k in range(1,nh+1) for g in(np.cos,np.sin))+(np.ones(len(t)),t-t.mean())];w=np.ones(len(t))
    for _ in range(40):c=np.linalg.lstsq(A*w[:,None],f*w,rcond=None)[0];e=f-A@c;w=np.where(e<-.006,.05,1.)
    return A@c
def grid(t,e):
    T=np.arange(t[0],t[-1],st_);v=np.interp(T,t,pd.Series(e).rolling(5,center=True,min_periods=2).median());k=np.array([abs(t-x).min()<.1 for x in T]);v[~k]=np.nan;return T,v
def hpf(v,days,lo,hi):q=v-pd.Series(v).rolling(int(days*12)|1,center=True,min_periods=int(days*4)).median().values;return np.clip(q,lo,hi)
def cc(q,L):a,b=q[:-L],q[L:];k=np.isfinite(a)&np.isfinite(b);return np.corrcoef(a[k],b[k])[0,1] if k.sum()>120 else np.nan
def st(q,p):return cc(q,round(p*12))+cc(q,round(2*p*12))
PP=np.arange(3,7.0,1/12);near=lambda q:max(st(q,x) for x in(P-1/12,P,P+1/12))
def rep(nm,q):
    S=np.array([st(q,p) for p in PP]);s=near(q);n=len(q)//18;b=q[:n*18].reshape(n,18);h=np.array([near(b[rng.permutation(n)].ravel()) for _ in range(400)]);print('%-52s match %.2f+%.2f  best period %.2f  share of periods better %.2f  random order %.3f'%(nm,cc(q,57),cc(q,114),PP[np.nanargmax(S)],np.nanmean(S>s),np.nanmean(h>=s)))
t,f=raw(98)
for days in(3,2,1.5,1):
    for nm,m in(('wave removed',wave(t,f,P)),('no wave removed',1.)):rep(f'{nm}, trend {days} d',hpf(grid(t,f-m)[1],days,-.04,.02))
for Pw in(3.7,4.2,5.4,6.1):rep(f'wave removed at a wrong period {Pw} d, trend 2 d',hpf(grid(t,f-wave(t,f,Pw))[1],2,-.04,.02))
for lo in(-.02,-.03,-.06,-.2):rep(f'wave removed, trend 2 d, losses cut at {-lo}',hpf(grid(t,f-wave(t,f,P))[1],2,lo,.02))
rep('wave with 4 parts removed, trend 2 d',hpf(grid(t,f-wave(t,f,P,4))[1],2,-.04,.02))
T,v=grid(t,f-wave(t,f,P));q=hpf(v,2,-.04,.02)
for a,b,nm in((60992,61019,'first 26 d'),(61019,61046,'last 26 d')):k=(T>=a)&(T<b);print(nm,'match after one turn %.2f, two turns %.2f'%(cc(q[k],57),cc(q[k],114)))
t2,f2=raw(110);q2=hpf(grid(t2,f2-wave(t2,f2,P))[1],2,-.04,.02);print('sector 110 (spots, few dips): one turn %.2f'%cc(q2,57))
# fake curves: real wave (sector 98 fit) + dips of the same shapes at random times
m=wave(t,f,P);e=f-m;L=pd.Series(e).rolling(5,center=True,min_periods=2).median().values;dips=[];G=L.copy()
while np.nanmin(G)<-.015:
    i=np.nanargmin(G);k=abs(t-t[i])<.5;dips.append((t[k]-t[i],np.minimum(e[k],0)));G[k]=0
qu=e[L>-.006];h=[]
for _ in range(300):
    g=m+rng.choice(qu,len(t))
    for dt,x in dips:
        c=rng.choice(t);o=np.argsort(dt);g=g+np.interp(t-c,dt[o],x[o],0,0)
    h.append(near(hpf(grid(t,g-wave(t,g,P))[1],2,-.04,.02)))
s=near(q);print('real %.2f; 300 fake curves with the same wave and %d dips at random times: median %.2f, 99%% %.2f, highest %.2f, share as high %.3f'%(s,len(dips),np.median(h),np.quantile(h,.99),max(h),np.mean(np.array(h)>=s)))
