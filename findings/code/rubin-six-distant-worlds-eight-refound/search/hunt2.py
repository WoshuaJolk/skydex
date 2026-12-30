# look for each unmatched object on every other night, and repeat at shifted false places to see how often luck does as well
import pickle,sys,glob,re,numpy as np,pandas as pd,multiprocessing as mp
from chase import mk,pred,NI; from farfit import FF,obspos; import one
S=3600.; SIG=.08; ZG=np.geomspace(24,160,70)
def allowed(A):
    F=FF(A.mjd.values,A.ra.values,A.dec.values,np.full(len(A),SIG),obspos(A.mjd.values)); sc=F.scan(ZG); k=sc[(sc.u<1)&(sc.c<sc.c.min()+9)]; return F,k,sc
def go(a):
    i,A,mag,off=a; A=A.copy(); A['ra']=A.ra+off[0]/np.cos(np.radians(A.dec.mean())); A['dec']=A.dec+off[1]; ra,dec,t0=A.ra.mean(),A.dec.mean(),A.mjd.mean(); D=[]; cov=[]
    for n in NI:
        if abs(n+.8-t0)>32 or n in set(A.night): continue
        d=one.load(f'yr/n{n}.parquet')
        if d is None: continue
        d=d[(np.abs(d.dec-dec)<.75)&(np.abs((d.ra-ra+180)%360-180)*np.cos(np.radians(dec))<.75)&(np.abs(d.mag-mag)<1.0)]
        if len(d): D.append(d[['ra','dec','mjd','mag','visit','measurement_id']].assign(night=n))
    if not D: return i,off,0,A,0
    D=pd.concat(D,ignore_index=True); C0=A; best=(0,A)
    F,k,_=allowed(A)
    if not len(k): return i,off,-1,A,len(D)
    def cand(A):
        F,k,_=allowed(A)
        if not len(k): return D.iloc[:0]
        Th=(A.mjd.values-A.mjd.mean())*24; sv=SIG/np.sqrt(np.sum(Th**2)); b=np.full(len(D),9e9); O=obspos(D.mjd.values); tol=1.+2.5*sv*np.abs(D.mjd.values-A.mjd.mean())*24
        for z in np.unique(np.r_[k.z.values]):
            r,e=pred(F,F.solve(z)[4],D.mjd.values,O); b=np.minimum(b,np.hypot(((D.ra.values-r+180)%360-180)*np.cos(np.radians(dec)),D.dec.values-e)*S)
        return D[(b<np.minimum(tol,90))&~np.isin(D.mjd.values.round(7),A.mjd.values.astype(float).round(7))&~np.isin(D.visit.values.astype('int64'),A.visit.values.astype('int64'))]
    def fits(B):
        F,k,sc=allowed(B); 
        if not len(k): return False
        z=k.z[k.c.idxmin()]; _,u,ex,ey,_=F.solve(z); return np.hypot(ex,ey).max()<.35
    seeds=cand(A); ns=len(seeds)
    for _,c in seeds.sort_values('mjd',key=lambda x:np.abs(x-t0)).head(150).iterrows():
        B=pd.concat([A,D.loc[[c.name]]]).sort_values('mjd')
        if not fits(B): continue
        for _ in range(12):
            e=cand(B)
            if not len(e): break
            add=False
            for _,q in e.sort_values('mjd',key=lambda x:np.abs(x-t0)).head(12).iterrows():
                B2=pd.concat([B,D.loc[[q.name]]]).sort_values('mjd')
                if fits(B2): B=B2; add=True; break
            if not add: break
        s=B.night.nunique()*10+len(B)-len(A)
        if s>best[0]: best=(s,B)
    return i,off,best[0],best[1],ns
if __name__=='__main__':
    part,NC=int(sys.argv[1]),int(sys.argv[2]); f=pd.read_pickle('pool.pkl'); f=f[f.mpc==''].copy(); cos=(np.abs(f.ra-150)<3)&(np.abs(f.dec-2.3)<3); f=f[cos if part else ~cos]; rg=np.random.default_rng(7); J=[]; I=list(f.index)
    for i,r in f.iterrows():
        d=one.load(f'yr/n{r.night}.parquet'); A=d[d.measurement_id.isin(r.ids)].drop_duplicates('visit').assign(night=r.night)[['ra','dec','mjd','mag','visit','measurement_id','night']].sort_values('mjd'); J.append((i,A,r.mag,(0.,0.)))
        for _ in range(NC): th=rg.uniform(0,6.28); q=rg.uniform(.06,.3); J.append((i,A,r.mag,(q*np.cos(th),q*np.sin(th))))
    with mp.get_context('spawn').Pool(4 if part==0 else 3) as p: R=p.map(go,J,chunksize=2)
    pickle.dump(R,open(f'hunt2_{part}.pkl','wb')); rows=[]
    for i in I:
        r=[x for x in R if x[0]==i and x[1]==(0.,0.)][0]; c=np.array([x[2] for x in R if x[0]==i and x[1]!=(0.,0.)]); B=r[3]; F,k,_=allowed(B)
        if not len(k): continue
        q=k.iloc[(np.log(k.u/.5)).abs().argmin()]; m=B.mag.median(); H=lambda z:m-5*np.log10(z*(z+1))
        rows.append(dict(i=i,score=r[2],luck=(c>=max(r[2],1)).sum(),nn=B.night.nunique(),dots=len(B),nights=' '.join(f'{a_}:{b_}' for a_,b_ in B.groupby('night').size().items()),ra=B.ra.iloc[0],dec=B.dec.iloc[0],zlo=k.z.min(),z=q.z,zhi=k.z.max(),mag=m,H=H(q.z),Hlo=H(k.z.max()),D=1329/np.sqrt(.12)*10**(-H(q.z)/5)))
    v=pd.DataFrame(rows).sort_values(['luck','score'],ascending=[True,False]); v.to_pickle(f'h2_{part}.pkl'); pd.set_option('display.width',240); print(f'control places per object {NC}'); print(v.round(2).to_string(index=False))
