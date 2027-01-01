"""Refit Gaia DR4 epoch astrometry: motion, split halves, jackknife, scan angle, pm=0 test."""
import numpy as np, pandas as pd, sys
f=sys.argv[1]; d=pd.read_csv(f)
def arr(s,b=False):
    if not isinstance(s,str): return np.full(10,np.nan)
    v=[x.strip() for x in s.strip('()').split(',')]
    return np.array([x.lower()=='true' for x in v]) if b else np.array([float(x) if x.lower() not in('nan','null','') else np.nan for x in v])
R=[]
for i,r in d.iterrows():
    t=arr(r.obs_time_tcb); y=arr(r.centroid_pos_al); e=arr(r.centroid_pos_error_al); u=arr(r.used_by_agis_al,True); th=np.radians(arr(r.scan_pos_angle)); cf=arr(r.colour_factor_al)
    n=min(map(len,(t,y,e,u,th,cf)))
    for k in range(n): R.append((i,t[k],y[k],e[k],u[k],th[k],r.parallax_factor_al,cf[k]))
a=pd.DataFrame(R,columns='tr t y e u th pf cf'.split()); a['yr']=a.t/1e9/86400/365.25+2010.0-2017.5
a=a[a.u.astype(bool)&np.isfinite(a.y)&np.isfinite(a.e)].reset_index(drop=True)
print('obs',len(a),'transits',a.tr.nunique(),'years %.2f to %.2f'%(a.yr.min()+2017.5,a.yr.max()+2017.5))
def fit(a,cols,pc=True):
    s,c=np.sin(a.th),np.cos(a.th)
    D={'x':s,'y':c,'px':a.pf,'mx':s*a.yr,'my':c*a.yr,'ax':s*a.yr**2/2,'ay':c*a.yr**2/2,'cf':a.cf}
    A=np.array([D[k] for k in cols]).T; w=1/a.e.values; M=A*w[:,None]; b=a.y.values*w
    C=np.linalg.inv(M.T@M); p=C@(M.T@b); r=b-M@p; return p,np.sqrt(np.diag(C)),(r**2).sum(),r,C
P=['x','y','px','mx','my']
def show(n,a,cols=P):
    p,e,x,r,_=fit(a,cols); print('%-22s n=%4d chi2=%.1f '%(n,len(a),x)+' '.join('%s=%.3f+-%.3f'%(k,q,s) for k,q,s in zip(cols,p,e))); return p,e,x,r
print('mas, columns median pf',np.nanmedian(a.pf),'cf nan',a.cf.isna().sum())
p,e,x,r=show('all',a); show('no motion',a,['x','y','px']); show('no parallax',a,['x','y','mx','my']); show('motion+accel',a,P+['ax','ay'])
if a.cf.notna().all(): show('free colour term',a,P+['cf'])
print('chi2 cost of zero motion: %.1f for 2 dof'%(fit(a,['x','y','px'])[2]-x))
m=np.median(a.yr); show('first half',a[a.yr<m]); show('second half',a[a.yr>=m])
g=a.groupby('tr').th.first(); q=np.mod(a.th,np.pi)
show('scan angle <90',a[q<np.pi/2]); show('scan angle >90',a[q>=np.pi/2])
show('drop 3 sigma',a[np.abs(r)<3])
T=a.tr.unique(); J=np.array([fit(a[a.tr!=t],P)[0][3:] for t in T]); n=len(T); print('transit jackknife error',np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0)),'range',J.min(0),J.max(0))
rng=np.random.default_rng(1); G={t:a.index[a.tr==t].values for t in T}; B=np.array([fit(a.loc[np.concatenate([G[t] for t in rng.choice(T,n)])],P)[0][3:] for _ in range(1500)]); print('transit bootstrap',B.mean(0),B.std(0),'corr',np.corrcoef(B.T)[0,1]); d2=np.array([v@np.linalg.solve(np.cov(B.T),v) for v in [p[3:]]]); print('chi2 of zero motion, bootstrap covariance',d2)
