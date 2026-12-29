"""RULE_E point 6: refit the found orbit with the 2024-25 maps (LS DR10 sources masked), freeze, then score the set-aside later images against 2,000 shifted places."""
import io,urllib.request; from runE import *; from finB import fit,bary,vals,sc,st; from concurrent.futures import ThreadPoolExecutor as TP
i=sys.argv[1]; HOLD='decam_hold'; o=objB(i); score,Q,tgt,T0=pickle.load(open(f'topE_{i}.pkl','rb'))[0]; tgt=tgt.reshape(-1,2); print(i,'search score %.2f'%score,flush=True)
def crop(m,c,h):
    a=np.rint(c/PX).astype(int)-m['lo']; H,W=m['im'].shape; x0,x1,y0,y1=max(0,a[0]-h),min(W,a[0]+h),max(0,a[1]-h),min(H,a[1]+h)
    if x1<=x0 or y1<=y0: return None
    q=dict(m); q['im']=m['im'][y0:y1,x0:x1].copy(); q['lo']=m['lo']+[x0,y0]; return q
f=f'cropE_{i}.pkl'
if os.path.exists(f): A=pickle.load(open(f,'rb'))
else:
    fs=[x for x in sorted(glob.glob(f'{CUT}/{i}_*.npz')) if float(os.path.basename(x).split('_')[1])<60830]; A=[]
    for m in loadE(o,fs):
        q=crop(m,tgt[np.argmin(abs(T0-m['mjd']))],270)
        if q is not None and (q['im']!=0).any(): q['im']=(q['im']*np.float32(SC)); A.append(q)
    pickle.dump(A,open(f,'wb'))
print('2024-25 maps on the path',len(A),flush=True)
def bricks(pts):
    b=fits.getdata('bricks.fits.gz'); S=set()
    for a,d in pts: k=(b['ra1']<a+.03)&(b['ra2']>a-.03)&(b['dec1']<d+.03)&(b['dec2']>d-.03); S|=set(b['brickname'][k])
    def one(n):
        for t in range(4):
            try: h=urllib.request.urlopen(f'https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/south/tractor/{n[:3]}/tractor-{n}.fits',timeout=170).read(); break
            except Exception as e: err=e; time.sleep(5)
        else: raise SystemExit(f'{n} {err!r}')
        t=fits.open(io.BytesIO(h))[1].data; t=t[t['brick_primary']]; g=lambda c:22.5-2.5*np.log10(np.maximum(t['flux_'+c],1e-3)); return np.c_[t['ra'],t['dec'],g('g'),g('r'),g('i'),g('z')]
    with TP(5) as ex: Z=np.vstack(list(ex.map(one,sorted(S))))
    q=Z[:,2:]; q[q>29.9]=99; k=np.zeros(len(Z),bool)
    for a,d in pts: k|=np.hypot((Z[:,0]-a)*np.cos(np.radians(d)),Z[:,1]-d)<.034
    return Z[k]
def radec(p,T): w=o.sky(p,utc2tdb(T),obs_ctio(T))[0]; return np.c_[np.degrees(np.arctan2(w[:,1],w[:,0]))%360,np.degrees(np.arcsin(w[:,2]))]
def mask(M,S,val):
    c0=o.proj(o.unit(S[:,0],S[:,1]))/PX; mg=S[:,2:].min(1); R=np.where(mg>23.5,1.0,np.where(mg>22,1.5,np.where(mg>20,2.5,np.where(mg>18,4,8))))/PX
    for m in M:
        h,w=m['im'].shape; c=c0-m['lo']; k=(c[:,0]>-30)&(c[:,0]<w+30)&(c[:,1]>-30)&(c[:,1]<h+30)
        for (x,y),r in zip(c[k],R[k]):
            x0,x1=int(max(0,x-r)),int(min(w,x+r+2)); y0,y1=int(max(0,y-r)),int(min(h,y+r+2))
            if x1>x0 and y1>y0: yy,xx=np.mgrid[y0:y1,x0:x1]; q=m['im'][y0:y1,x0:x1]; q[np.hypot(xx-x,yy-y)<r]=val
# start orbit: match Roman and the found path
td=utc2tdb(T0); ob=obs_ctio(T0); p0=o.fit4(*Q)[0]; W=1/np.r_[o.err,o.err]; y=o.obsxy.T.ravel(); fr=lambda p:o.proj(o.sky(p,o.t,o.ob)[0]).T.ravel(); fd=lambda p:o.proj(o.sky(p,td,ob)[0]).ravel(); w=.2*np.sqrt(len(T0))/3
for _ in range(3): J=np.stack([np.r_[(fr(p0+st*np.eye(6)[k])-fr(p0))*W,(fd(p0+st*np.eye(6)[k])-fd(p0))/w] for k in range(6)],1); q,*_=np.linalg.lstsq(J,np.r_[(y-fr(p0))*W,(tgt.ravel()-fd(p0))/w],rcond=None); p0=p0+q*st
print('start: worst miss of the found path %.2f"'%abs(fd(p0)-tgt.ravel()).max()); TA=np.array(sorted({m['mjd'] for m in A})); u=sc(vals(o,p0,A),A); S=bricks(radec(p0,TA)); mask(A,S,0); p,P,b=fit(o,A,p0); v=vals(o,p,A); N={n:sc(np.array([x for x,m in zip(v,A) if m['night']==n]),[m for m in A if m['night']==n]) for n in {m['night'] for x,m in zip(v,A) if x!=0}}
def pr(p,P,t): e=np.array([bary(o,q) for q in P[::3]]).std(0); print(t,'bary a e i q r',bary(o,p).round(3),'+-',e.round(3))
print('2024-25 at start %.2f; masked and refitted %.2f, images %d, nights + %d/%d'%(u,b[1],(v!=0).sum(),sum(x>0 for x in N.values()),len(N)),{c:round(float(sc(np.array([x for x,m in zip(v,A) if m['band']==c]),[m for m in A if m['band']==c])),1) for c in 'gri'},'Roman chi2 %.1f/%d'%(b[2],2*len(o.t)-6)); pr(p,P,'frozen'); pickle.dump((p,P),open(f'frozE_{i}.pkl','wb'))
hs=sorted(glob.glob(f'{HOLD}/{i}_*.npz')); print('set-aside maps on disk',len(hs),flush=True); H=[]
TH=np.array([float(os.path.basename(x).split('_')[1]) for x in hs]); XY=o.proj(o.sky(p,utc2tdb(TH),obs_ctio(TH))[0]); SH=bricks(radec(p,np.unique(TH)))
for x,c in zip(hs,XY):
    m=resample(o,x)
    if not m['im'].size: continue
    q=crop(m,c,370)
    if q is None: continue
    mask([q],SH,np.nan); g=np.isfinite(q['im']); vv=q['im'][g]
    if g.sum()<2000: continue
    z=np.median(vv); r=1.4826*np.median(abs(vv-z)); q['im']=np.where(g,np.clip((q['im']-z)/r,-3.5,3.5),0).astype('f4'); q['s']/=max(1,r); H.append(q)
T=np.array([m['mjd'] for m in H]); X=lambda q:o.proj(o.sky(q,utc2tdb(T),obs_ctio(T))[0]); f0=X(p); e=np.array([X(q) for q in P[::20]]).std(0); s=np.array([m['s'] for m in H]); nt=np.array([m['night'] for m in H])
def at(dx,dy):
    v=np.zeros(len(H))
    for k,m in enumerate(H):
        a,b=np.rint((f0[k]+[dx,dy])/PX).astype(int)-m['lo']; h,w=m['im'].shape; v[k]=m['im'][b,a] if 0<=a<w and 0<=b<h else 0
    return ((v*s).sum()/np.sqrt(((v!=0)*s*s).sum()) if (v!=0).any() else 0),v
z,v=at(0,0); rng=np.random.default_rng(5); g=rng.uniform(8,85,2000); t=rng.uniform(0,6.283,2000); C=np.array([at(a*np.cos(c),a*np.sin(c))[0] for a,c in zip(g,t)]); near=max((at(x,y)[0],x,y) for x in np.arange(-2.16,2.2,.27) for y in np.arange(-2.16,2.2,.27))
print('SET-ASIDE score %.2f'%z,'images',(v!=0).sum(),'forecast error "',e.max(0).round(2),'| shifted 2000: 99.9%% %.2f max %.2f, as high %d'%(np.percentile(C,99.9),C.max(),(C>=z).sum()),'| best nearby',np.round(near,2),'->','PASS' if z>np.percentile(C,99.9) else 'NOT PASSED')
print('  by night',{n:round(float((v*s)[nt==n].sum()/np.sqrt(((v!=0)*s*s)[nt==n].sum())),1) for n in sorted(set(nt)) if (v[nt==n]!=0).any()},flush=True)
f=(v*s).sum()/((v!=0)*s*s).sum(); print('  brightness r from set-aside %.2f'%(25-2.5*np.log10(max(f,1e-3)))); p2,P2,b2=fit(o,A+H,p); pr(p2,P2,'all images: score %.2f Roman chi2 %.1f'%(b2[1],b2[2])); pickle.dump((p2,P2,z,C,A,H),open(f'finE_{i}.pkl','wb'))
