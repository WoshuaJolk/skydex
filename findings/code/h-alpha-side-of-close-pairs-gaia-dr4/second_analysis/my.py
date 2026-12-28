"""Sceptic's own measurement. No import from the team's scripts. Reads dl/xp parquet files, the scan law and the pair table only.
Per visit: RP flux on a common grid, aligned on samples 20 to 46 only (the line, 11 to 20, is masked), then the emission residual is projected on the derivative of a Gaussian bump.
my.py LIST.csv OUT.pkl   (LIST: id,kind)   stores per-visit p (line motion, in units of continuum height x mas), scan angle, time, and the line height."""
import sys,numpy as np,pandas as pd,pickle,warnings; warnings.filterwarnings('ignore')
T=''
st,s1,s2=(np.load(T+f'dl/scan_{k}.npy',mmap_mode='r') for k in ('t','a1','a2'))
G=np.arange(7.,47.,.5); X0=15.85; SIG=float(1.0)
def visits(i,band='rp',tg=None):
    d=pd.read_parquet(T+f'dl/xp/{tg or i}.parquet',filters=[('source_id','==',int(i))],columns=['transit_id',f'rp_obs_time',f'{band}_pseudo_wavelength',f'{band}_flux',f'{band}_masked_samples']).drop_duplicates('transit_id'); Y=[];A=[];t=[];F=[];sm=[]
    for r in d.itertuples(index=False):
        u,f,ms=r[2],r[3],r[4]
        if u is None or f is None or len(f)<40: continue
        u,f=np.asarray(u,float),np.asarray(f,float); ok=np.isfinite(u)&np.isfinite(f)
        if ms is not None and len(ms): ok[[m for m in ms if m<len(ok)]]=False
        if ok.sum()<40 or ok[(u>9)&(u<24)].mean()<1: continue
        n=int(r.transit_id); ob=204800*((n>>17)&0x3FFFFFFFFFF); fo=(n>>15)&3; j=int(np.searchsorted(st,ob)); j=min(max(j,1),len(st)-1); j=j if abs(st[j]-ob)<abs(st[j-1]-ob) else j-1
        if abs(int(st[j])-ob)>30e9: continue
        a=float(s1[j] if fo==0 else s2[j])
        if not np.isfinite(a): continue
        Y.append((u[ok],f[ok])); A.append(np.radians(a)); t.append(r.rp_obs_time); F.append(f[ok].sum()); sm.append(58.933/np.median(np.diff(u[ok])))
    return Y,np.array(A),np.array(t,float),np.array(F),np.array(sm)
def measure(i,tg=None,extra=None,x0=X0,sig=SIG):
    V,A,t,F,pm=visits(i,tg=tg)
    if len(V)<15: return None
    if extra: V=extra(V,A,F,pm)
    n=len(V); s=np.zeros(n); al=(G>=20)&(G<=46)
    Y=np.array([np.interp(G,u,f/f.sum()) for u,f in V])
    for _ in range(5):
        m=np.median(Y,0); m=m/m.sum(); D=np.gradient(m,G)
        for k,(u,f) in enumerate(V):
            B=np.c_[m,D,m*(G-30)/15][al]/np.sqrt(m[al])[:,None]; q=np.linalg.lstsq(B,Y[k][al]/np.sqrt(m[al]),rcond=None)[0]; s[k]+=np.clip(-q[1]/q[0],-.5,.5)
        s-=np.median(s); Y=np.array([np.interp(G,u-s[k],f/f.sum()) for k,(u,f) in enumerate(V)])
    m=np.median(Y,0); D=np.gradient(m,G); k=(G>=x0-5)&(G<=x0+6); L=np.exp(-.5*((G-x0)/sig)**2); g=G[k]-x0; C=np.median(m[(G>=x0+3.5)&(G<=x0+5)])
    N=np.c_[m[k],D[k],m[k]*g,m[k]*g*g,np.ones(k.sum()),L[k]*C]; h=-np.gradient(L,G)[k]*C; Q,_=np.linalg.qr(N/np.sqrt((N**2).sum(0))); h2=h-Q@(Q.T@h); p=np.array([(y[k]/y[(G>=9)&(G<=46)].sum()*m[(G>=9)&(G<=46)].sum())@h2/(h2@h2) for y in Y])*pm
    # line height over a straight continuum
    c=((G>=x0-5)&(G<=x0-3.3))|((G>=x0+3.3)&(G<=x0+6)); 
    return dict(id=str(i),p=p,a=A,t=t,s=s*pm,F=F,n=n,m=m,Y=Y.astype(np.float32),pm=float(np.median(pm)),C=C)
if __name__=='__main__':
    J=pd.read_csv(sys.argv[1],dtype=str); R=[]
    for z,r in enumerate(J.itertuples()):
        try: q=measure(r.id)
        except Exception as e: print(r.id,e,flush=True); continue
        if q: q['kind']=r.kind; R.append(q)
        if z%50==0: print(z,flush=True)
    pickle.dump(R,open(sys.argv[2],'wb')); print('DONE',len(R))
