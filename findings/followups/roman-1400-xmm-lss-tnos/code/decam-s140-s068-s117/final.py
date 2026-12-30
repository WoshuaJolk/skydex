"""After the frozen test: one fit to Roman + all DECam images, magnitudes, and per-image table."""
import sys; from search import *; from refine import like; from astropy.time import Time
i=sys.argv[1]; o=objs([i])[i]; p0,_=pickle.load(open(f'orbit_{i}.pkl','rb')); pf=p0.copy()
M=load(o,files(i)); H=load(o,sorted(glob.glob(f'hold/{i}_*.npz')),static=False)
for m in M: m['set']='fit'
for m in H: m['set']='test'
A=M+H; T,buf,meta,s=pack(A); td=utc2tdb(T); ob=obs_ctio(T); W=1/np.r_[o.err,o.err]; y=o.obsxy.T.ravel(); fr=lambda p:o.proj(o.sky(p,o.t,o.ob)[0]).T.ravel(); fd=lambda p:o.proj(o.sky(p,td,ob)[0]).ravel(); st=np.array([.01,.01,.01,.01,1e-7,1e-6])
rng=np.random.default_rng(2)
for rep in range(2):
    R0=fr(p0);D0=fd(p0);JR=np.stack([fr(p0+st*np.eye(6)[k])-R0 for k in range(6)],1);JD=np.stack([fd(p0+st*np.eye(6)[k])-D0 for k in range(6)],1)
    def L(q): u,w=like(D0+JD@q,buf,meta,s,PX); r=(y-R0-JR@q)*W; return .5*max(u,0)**2/w-.5*r@r,u/w**.5,r@r
    Hs=(JR*W[:,None]).T@(JR*W[:,None])+JD.T@JD/len(T)*400/.45**2; C=np.linalg.cholesky(np.linalg.inv(Hs)); x=np.zeros(6); l=L(x); best=(l,x); ch=[]
    for k in range(24000):
        xn=x+C@rng.standard_normal(6)*.8; ln=L(xn)
        if np.log(rng.random())<ln[0]-l[0]: x,l=xn,ln
        if l[0]>best[0][0]: best=(l,x)
        if k>4000 and k%20==0: ch.append(x)
    P=p0+np.array(ch)*st; p0=p0+best[1]*st
E=np.array([o.elems(p) for p in P[::2]]); e=o.elems(p0); q=E[:,0]*(1-E[:,1]); print(i,'joint score',round(best[0][1],2),'Roman chi2',round(best[0][2],1),'/',2*len(o.t)-6); print('  a %.3f+-%.3f e %.4f+-%.4f i %.4f+-%.4f r %.3f q %.2f+-%.2f'%(e[0],E[:,0].std(),e[1],E[:,1].std(),e[2],E[:,2].std(),e[3],e[0]*(1-e[1]),q.std()))
D=(o.proj(o.sky(p0,td,ob)[0])-o.proj(o.sky(pf,td,ob)[0])); print('  shift of final from frozen orbit at test dates max"',np.abs(D).max().round(2))
G=np.load('gaia.npy'); c=G[:,5]; k=(G[:,4]>16)&(G[:,4]<19.5)&(c>.3)&(c<3.2); c=c[k]; gr=np.median(-.09837+.08592*c+.1907*c**2-.1701*c**3+.02263*c**4); gi=np.median(-.293+.6404*c-.09609*c**2-.002104*c**3); gg=np.median(.2199-.6365*c-.1548*c**2+.0064*c**3)
def samp(P,m): 
    j=np.searchsorted(T,m['mjd']); a=int(round(P[j,0]/PX))-m['lo'][0]; b=int(round(P[j,1]/PX))-m['lo'][1]; return m['im'][b,a] if 0<=a<m['im'].shape[1] and 0<=b<m['im'].shape[0] else 0.
PF=o.proj(o.sky(pf,td,ob)[0]); PJ=o.proj(o.sky(p0,td,ob)[0]); w=o.sky(pf,td,ob)[0]; ra=np.degrees(np.arctan2(w[:,1],w[:,0]))%360; de=np.degrees(np.arcsin(w[:,2]))
for b,off in (('r',gr),('i',gi),('g',gg)):
    S=[(samp(PJ,m),m['s']/RATIO[b]) for m in A if m['band']==b]; S=np.array([z for z in S if z[0]!=0]); f=(S[:,0]*S[:,1]).sum()/(S[:,1]**2).sum(); ef=(S[:,1]**2).sum()**-.5; print(f'  {b}: {25-2.5*np.log10(f)-off:.2f} +- {1.086*ef/f:.2f} (n={len(S)})')
with open(f'images_{i}.csv','w',newline='') as f:
    z=csv.writer(f); z.writerow('object,set,mjd_utc_mid,night,filter,ra_frozen_deg,dec_frozen_deg,snr_at_frozen_position,weight'.split(','))
    for m in sorted(A,key=lambda m:m['mjd']):
        v=samp(PF,m); j=np.searchsorted(T,m['mjd'])
        if v!=0: z.writerow([i,m['set'],f"{m['mjd']:.6f}",m['night'],m['band'],f'{ra[j]:.6f}',f'{de[j]:.6f}',f'{v:.3f}',f"{m['s']:.4f}"])
u=[m['mjd'] for m in A if m['band'] in 'ri' and samp(PF,m)!=0]; print('  first image',Time(min(u),format='mjd').iso[:10],'arc to last Roman (d)',round(o.t.max()-min(u),1),'nights',len({m['night'] for m in A if samp(PF,m)!=0}),'images',sum(samp(PF,m)!=0 for m in A))
pickle.dump((p0,P),open(f'final_{i}.pkl','wb')); x,v=o.state(p0); print('  state MJD TDB',T0,np.r_[x,v].tolist())
