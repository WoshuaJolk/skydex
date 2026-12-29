import pandas as pd,numpy as np
f=pd.read_pickle('fast.pkl'); f['grp']=-1; g=0
E=[]
for i,a in f.iterrows():
    for j,b in f.iterrows():
        dt=b.t-a.t
        if not .5<dt<4.2: continue
        dv=np.hypot(a.vx-b.vx,a.vy-b.vy); 
        if dv>.06*a.rate*dt+.05+.05*a.rate: continue
        ex=((b.ra-a.ra+180)%360-180)*np.cos(np.radians((a.dec+b.dec)/2))-(a.vx+b.vx)/2*dt; ey=b.dec-a.dec-(a.vy+b.vy)/2*dt; s=np.hypot(ex,ey)
        if s<.04*dt+.02*a.rate*dt and abs(a.mag-b.mag)<1.0: E.append((i,j,round(dt,2),round(dv,3),round(s,4)))
par=list(range(len(f)))
def r(x):
    while par[x]!=x: x=par[x]
    return x
for i,j,*_ in E: par[r(j)]=r(i)
f['grp']=[r(i) for i in range(len(f))]; f.to_pickle('fast2.pkl')
for k,s in f.groupby('grp'):
    if s.night.nunique()>1:
        print(f"-- group {k} nights {sorted(s.night.unique())} known={sorted(set(s.known)-{''})}")
        for i,a in s.sort_values('t').iterrows(): print(f"    {i:3d} {a.night} n={a.n:3d} {a.ra:.3f} {a.dec:+.3f} rate {a.rate:.3f} pa {a.pa:.0f} mag {a.mag:.2f} rel {a.rel:.2f}")
print('groups single-night unknown:',(f.groupby('grp').night.nunique()==1).sum(), 'total distinct',f.grp.nunique())
