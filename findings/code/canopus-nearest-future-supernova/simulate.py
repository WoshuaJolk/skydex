# final joint simulation, 2,000 draws, with measured masses, orbits and separated light for the leading stars; writes final.csv
from lib import *; import sys; from tracks import sample; from path import distances,at
# hip, name, parallax, err, logT, err, logL, err, speed, err, mass prior, err
C=[(65474,'Spica',13.06,.70,4.403,.012,4.31,.08,-.5,1.1,11.43,1.15),
(62434,'Beta Crucis',11.71,.98,4.431,.012,4.41,.08,12.,3.,14.5,.7),
(68702,'Beta Centauri Aa',9.04,.06,4.40,.02,4.40,.10,9.6,2.,12.02,.4),
(68702,'Beta Centauri Ab',9.04,.06,4.40,.02,4.28,.10,9.6,2.,10.58,.4),
(60718,'Acrux Aa',9.37,.13,4.462,.012,4.47,.06,19.2,1.,17.2,1.2),
(60718,'Acrux Ba',9.37,.13,4.431,.02,4.14,.08,19.2,1.5,12.4,1.),
(81377,'Zeta Ophiuchi',7.81,.30,4.505,.02,4.80,.10,12.2,3.3,19.5,1.5),
(86670,'Kappa Scorpii A',6.4,.4,4.389,.02,4.10,.10,-1.6,3.,11.1,1.2),
(86670,'Kappa Scorpii B',6.4,.4,4.38,.02,4.00,.10,-1.6,3.,10.0,1.1),
(85927,'Lambda Scorpii A',8.93,.40,4.40,.02,4.15,.12,-3.,3.4,10.4,1.3),
(80569,'Chi Ophiuchi',6.51,.10,4.332,.03,3.96,.10,-4.7,2.5,np.nan,0),
(30438,'Canopus',10.55,.56,3.869,.01,4.22,.04,20.3,.5,np.nan,0),
(80763,'Antares',5.89,1.0,3.563,.02,4.99,.10,-3.5,1.,np.nan,0),
(27989,'Betelgeuse',5.0,.8,3.556,.012,5.05,.10,21.,1.5,np.nan,0),
(78820,'Beta-1 Scorpii',8.07,.78,4.415,.02,4.25,.10,-3.,3.,np.nan,0),
(84345,None),(92791,None)]   # last two: cool giants of 2 to 4 Suns by published work
def run(seed=11,N=1000,model='A',thr=(8.5,1.),over={},only=None,wide=0,cool=False):
    rng=np.random.default_rng(seed); d=pd.read_csv('stars.csv'); cur={c[0] for c in C}; TH=rng.normal(*thr,N); R=[]
    b=d[~d.HIP.isin(cur)].copy()
    if not cool: b=b[~((b['T']<4500)&(b.lL<4.3)&b.sp.str.match(r'M'))]
    for r in b[b.psn.fillna(0)>.02].itertuples(): R.append((r.HIP,r.nm if isinstance(r.nm,str) and r.nm else f'HIP {r.HIP}',r.P,r.eP,r.lT,r.eT,r.lL,np.hypot(r.eL,.0 if isinstance(r.pub,str) and r.pub else .87*r.eP/r.P),r.V,r.eV,np.nan,0))
    R+= [c for c in C if c[1]]; pm=d.set_index('HIP')[['ra','dec','A','Bm','eA','eB']]; T=np.full((len(R),N),np.inf,np.float32); D=T.copy(); O=[]
    for i,c in enumerate(R):
        c=list(c); 
        for k,v in over.get(c[1],{}).items(): c[k]=v
        if only and c[1] not in only: O.append([c[0],c[1]]+[np.nan]*9); continue
        p=pm.loc[c[0]]; s=sample(c[4],np.hypot(c[5],wide),c[6],c[7],N*8,rng)
        if s is None: O.append([c[0],c[1]]+[np.nan]*9); continue
        w=np.ones(N*8) if c[10]!=c[10] else np.exp(-.5*((s[0]-c[10])/c[11])**2); j=rng.choice(N*8,N,p=w/w.sum()); M,rem=s[0][j],s[1][j]; sn=M>TH
        if sn.mean()<.01: O.append([c[0],c[1],1000/c[2],np.median(M),np.median(rem),sn.mean()]+[np.nan]*5); continue
        X=distances(np.full(N,p.ra),np.full(N,p.dec),np.maximum(rng.normal(c[2],c[3],N),.3),rng.normal(p.A,p.eA,N),rng.normal(p.Bm,p.eB,N),rng.normal(c[8],c[9],N),steps=int(min(rem[sn].max(),45)/.1)+2,model=model)
        x=at(X,np.minimum(rem,44)); T[i,sn]=rem[sn]; D[i,sn]=x[sn]; O.append([c[0],c[1],1000/c[2],np.median(M),np.median(rem),sn.mean(),*np.percentile(x[sn],[16,50,84]),*np.percentile(rem[sn],[16,84])])
    return pd.DataFrame(O,columns='HIP name now M rem psn d16 d50 d84 t16 t84'.split()),T,D
def report(o,T,D,top=7):
    for tm in (1,2,3,5,10):
        m=T<tm; X=np.where(m,D,np.inf); k=X.argmin(0); md=X.min(0); ok=np.isfinite(md); q=[round(float((md<x).mean()),3) for x in (30,50,75,100,125,150)]
        print(f'{tm:>2} Myr: nearest at {np.percentile(md[ok],50):.0f} ({np.percentile(md[ok],16):.0f}-{np.percentile(md[ok],84):.0f}) pc; chance within 30/50/75/100/125/150 pc {q};',{o.name[i]:round(float(((k==i)&ok).mean()),2) for i in np.argsort(-np.bincount(k[ok],minlength=len(o)))[:top]})
if __name__=='__main__':
    o,T,D=run(N=2000); o.to_csv('final.csv',index=False); np.savez('final.npz',T=T,D=D); report(o,T,D); pd.set_option('display.width',200)
    print(o[(o.psn>.2)].sort_values('d50').head(25).round(2).to_string(index=False)); print(o[(o.psn>.2)&(o.rem<3)&(o.d50<330)].sort_values('d50').round(2).to_string(index=False)); print('within 1 kpc per Myr',((T<5)&(D<1000)).sum(0).mean()/5)
