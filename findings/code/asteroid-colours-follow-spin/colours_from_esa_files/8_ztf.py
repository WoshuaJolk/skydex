"""ZTF alerts of the 25 chosen and 25 quiet asteroids -> data/ztf.npz with my own geometry"""
import csv,numpy as np,duckdb
import os; T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; LT=499.004784/86400; ob=np.radians(23.4392911)
sp={r[0]:r[1:] for r in duckdb.connect().execute(f"select num,nm,lam,bet,p,jd0,phi0,grp from '{T}data/spins.parquet' where grp in ('A','B')").fetchall()}
out={k:[] for k in 'num set t lon lat band y e ph rb field'.split()}; mx=0
for st,f in ((1,'ztf_list'),(0,'ztf_ctl')):
    for n in map(int,open(T+f'data/{f}.txt').read().split()):
        R=list(csv.DictReader(open(T+f'data/ztf/{n}.csv'))); F=lambda k:np.array([float(r[k]) if r.get(k) not in (None,'','nan') else np.nan for r in R])
        g=np.stack([F('px_ec'),F('py_ec'),F('pz_ec')]); h=np.stack([F('px_h_ec'),F('py_h_ec'),F('pz_h_ec')]); m,e,fid,jd=F('i:magpsf'),F('i:sigmapsf'),F('i:fid'),F('i:jd'); Do,Dh=np.linalg.norm(g,axis=0),np.linalg.norm(h,axis=0)
        ra,de=np.radians(F('i:ra')),np.radians(F('i:dec')); u=np.stack([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]); ue=np.stack([u[0],np.cos(ob)*u[1]+np.sin(ob)*u[2],-np.sin(ob)*u[1]+np.cos(ob)*u[2]]); sep=np.degrees(np.arccos(np.clip((ue*g/Do).sum(0),-1,1)))*3600; mx=max(mx,np.nanmedian(sep))
        ok=np.isfinite(m+e+Do+Dh)&(fid<3)&(m>12.8)&(e<.12)&~((F('i:distnr')<5)&(F('i:magnr')<m+4)); b=-g/Do-h/Dh; b/=np.linalg.norm(b,axis=0); ph=np.degrees(np.arccos(np.clip((g*h).sum(0)/Do/Dh,-1,1)))
        nm,lam,bet,P,jd0,ph0,_=sp[n]; l,q=np.radians(lam),np.radians(90-bet); x=np.cos(l)*b[0]+np.sin(l)*b[1]; yy=-np.sin(l)*b[0]+np.cos(l)*b[1]; X=np.cos(q)*x-np.sin(q)*b[2]; Z=np.sin(q)*x+np.cos(q)*b[2]
        t=jd+15/86400-LT*Do; lon=(np.degrees(np.arctan2(yy,X))-ph0-360*(t-jd0)*24/P)%360; lat=np.degrees(np.arcsin(np.clip(Z,-1,1)))
        for k,v in zip(out,(np.full(len(m),n),np.full(len(m),st),t,lon,lat,fid,m-5*np.log10(Do*Dh),e,ph,F('i:rb'),F('i:field'))): out[k].append(v[ok])
o={k:np.concatenate(v) for k,v in out.items()}; print('rows',len(o['t']),'worst median offset of the ephemeris vector from the measured position, arcsec',round(mx,1),'(J2000 frame if small)'); np.savez(T+'data/ztf.npz',**o)
