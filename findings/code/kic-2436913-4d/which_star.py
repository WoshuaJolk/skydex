"""which_star.py <folder with the raw Kepler strips> : separately written measurement of the dips of KIC 2436913 and of the star they come from.
1. Star shape: for every quarter the shape is taken from the cluster stars themselves (all Gaia stars in 36 x 36 pixels around the target, one free-form shape of cubic splines, no assumption of roundness). Check: the same fit gives the places of single stars, compared with Gaia.
2. Dips: for every transit the image in the dip is subtracted from a straight line in time through the images 2 to 11 hours before and after. The same is done at 21 other phases of the orbit; those images give the noise and its correlation between pixels.
3. Every Gaia star within 16 arcsec, and every place on a grid, is tried as the only source of the missing light."""
import csv,glob,json,os,sys,numpy as np,warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ProcessPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS; from scipy.interpolate import BSpline; from scipy.sparse import csr_matrix,vstack,kron,identity
P,T0,RA,DE=4.359120,854.970,290.1891794,37.7909370; DIR=sys.argv[1]; W=16; KN=np.arange(-6.5,6.51,.5); LIM=4.9
G=np.array([(float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag'])) for r in csv.DictReader(open(os.environ.get('STARS','gaia_field.csv')))]); G=G[(np.hypot((G[:,0]-RA)*np.cos(np.radians(DE)),G[:,1]-DE)<.035)&(G[:,2]<20.8)]
FL=1.74e5*10**(-.4*(G[:,2]-12)); SEP=3600*np.hypot((G[:,0]-RA)*np.cos(np.radians(DE)),G[:,1]-DE); TG=int(SEP.argmin()); GR=np.arange(-8,8.01,.25); LAM=float(os.environ.get('LAM','.001'))
def base(dx,dy):
    """cubic splines (columns) at the offsets dx, dy from a star; zero beyond LIM pixels"""
    dx,dy=np.ravel(dx),np.ravel(dy); ok=(np.abs(dx)<LIM)&(np.abs(dy)<LIM); n=len(KN)-4; i=np.flatnonzero(ok)
    if not len(i): return csr_matrix((len(dx),n*n))
    a=BSpline.design_matrix(dx[i],KN,3).toarray(); b=BSpline.design_matrix(dy[i],KN,3).toarray(); m=(a[:,:,None]*b[:,None,:]).reshape(len(i),-1); u,v=np.nonzero(m); return csr_matrix((m[u,v],(i[u],v)),shape=(len(dx),n*n))
def smooth():
    n=len(KN)-4; D=np.diff(np.eye(n),2,axis=0); return np.vstack([np.kron(D,np.eye(n)),np.kron(np.eye(n),D)])
def quarter(s):
    S=[]
    for i in (100000939,100000940):
        f=DIR+'/kplr%d-%s_lpd-targ.fits.gz'%(i,s)
        if os.path.exists(f):
            with fits.open(f) as h: H=h[1].header; d=h[1].data; k=[k[5:] for k in H if k.startswith('TTYPE') and H[k]=='FLUX'][0]; S.append((int(H['1CRV%sP'%k]),int(H['2CRV%sP'%k]),np.array(d['FLUX'],np.float32),np.array(d['TIME'],float),np.array(d['QUALITY'],int),H,k,h[0].header['QUARTER']))
    H,k=S[0][5],S[0][6]; w=WCS(naxis=2); w.wcs.crpix=[H['1CRPX'+k],H['2CRPX'+k]]; w.wcs.crval=[H['1CRVL'+k],H['2CRVL'+k]]; w.wcs.cdelt=[H['1CDLT'+k],H['2CDLT'+k]]; w.wcs.pc=[[H['11PC'+k],H['12PC'+k]],[H['21PC'+k],H['22PC'+k]]]; w.wcs.ctype=['RA---TAN','DEC--TAN']
    pos=lambda r,d: np.array(w.wcs_world2pix(r,d,0)); x0,y0=pos(RA,DE); cx,cy=int(round(float(x0))),int(round(float(y0))); t=S[0][3]; C=np.full((len(t),2*W+1,2*W+1),np.nan,np.float32)
    for c0,r0,F,_,_,_,_,_ in S:
        ox,oy=c0-S[0][0],r0-S[0][1]
        for j in range(F.shape[1]):
            y=j+oy-(cy-W)
            if 0<=y<2*W+1: a=max(0,ox-(cx-W)); b=min(2*W+1,ox+F.shape[2]-(cx-W)); C[:,y,a:b]=F[:,j,a+cx-W-ox:b+cx-W-ox]
    good=np.isfinite(C).mean(0)>.5; ok=np.isfinite(t)&((S[0][4]&~(128|8192))==0)&np.isfinite(C[:,good]).all(1); t,C=t[ok],C[ok]; yy,xx=np.mgrid[cy-W:cy+W+1,cx-W:cx+W+1]; med=np.median(C[::3],0); gx,gy=pos(G[:,0],G[:,1])
    u=good; X,Y,M=xx[u].astype(float),yy[u].astype(float),med[u]; use=[i for i in range(len(G)) if abs(gx[i]-cx)<W+5 and abs(gy[i]-cy)<W+5]; B=vstack([base(X-gx[i],Y-gy[i]) for i in use]).tocsr(); NP=len(X); solve=lambda A,y: np.linalg.solve(A.T@A,A.T@y); f=FL[use].copy(); lin=np.c_[np.ones(len(X)),(X-cx)/W,(Y-cy)/W]; R=smooth(); wt=1/np.sqrt(np.maximum(M,20)+(.03*np.maximum(M,0))**2)
    for it in range(4):   # shape and brightnesses in turn; brightness held near Gaia's
        A=np.hstack([(kron(csr_matrix(f[None]),identity(NP),format='csr')@B).toarray(),lin]); sc=float(np.median(np.sqrt(((A[:,:-3]*wt[:,None])**2).sum(0)))); q=solve(np.vstack([A*wt[:,None],np.hstack([R*sc*LAM,np.zeros((len(R),3))]),np.hstack([np.eye(R.shape[1])*sc*LAM*.03,np.zeros((R.shape[1],3))])]),np.r_[M*wt,np.zeros(len(R)+R.shape[1])]); c,bg=q[:-3],q[-3:]
        E=(B@c).reshape(len(use),NP).T*FL[use]; e=solve(np.vstack([E*wt[:,None],np.eye(len(use))/.15]),np.r_[(M-lin@bg)*wt,np.ones(len(use))/.15]); f=FL[use]*np.clip(e,.3,2.5)
    mod=E@e+lin@bg; g=np.arange(-LIM+.1,LIM,.2); gg=np.meshgrid(g,g); tot=float((base(*gg)@c).sum()*.04); it=use.index(TG)
    # places of single stars by the same shape: all others subtracted
    chk=[]
    for n,i in enumerate(use):
        r=np.hypot(X-gx[i],Y-gy[i])<2.6
        if not(14.5<G[i,2]<18 and r.sum()>=18 and n!=it): continue
        o=E.copy(); o[:,n]=0; rest=(M-lin@bg-o@e)[r]; ww=wt[r]
        if (o@e)[np.hypot(X-gx[i],Y-gy[i])<1.2].sum()>.35*(E[:,n]*e[n])[np.hypot(X-gx[i],Y-gy[i])<1.2].sum(): continue
        p=np.zeros(2)
        for _ in range(6):
            m=lambda a,b: base(X[r]-gx[i]-a,Y[r]-gy[i]-b)@c*FL[i]; m0=m(*p); J=np.c_[m0,(m(p[0]+.05,p[1])-m(p[0]-.05,p[1]))/.1,(m(p[0],p[1]+.05)-m(p[0],p[1]-.05))/.1]; z=np.linalg.lstsq(J*ww[:,None],rest*ww,rcond=None)[0]; p+=np.clip(z[1:]/z[0],-.3,.3)
        a,b=w.wcs_pix2world(gx[i]+p[0],gy[i]+p[1],0); chk.append((float(G[i,2]),float((a-G[i,0])*3600*np.cos(np.radians(DE))),float((b-G[i,1])*3600)))
    if os.environ.get('SHAPE'): k=np.array(chk); r2=np.hypot(X-x0,Y-y0)<4; return dict(Q=int(S[0][7]),shape_total=tot,fit_rms=float(np.std((M-mod)[r2])/np.median(M[r2])),target_flux_vs_gaia=float(e[it]),all_rms=float(np.std(((M-mod)/np.maximum(M,50)))),n=len(k),med=np.median(k[:,1:],0).round(2).tolist(),mad=(1.4826*np.median(np.abs(k[:,1:]-np.median(k[:,1:],0)),0)).round(2).tolist(),flux_scatter=float(np.std(e)))
    # dips
    v=(np.hypot(X-x0,Y-y0)<4.3); Z=C[:,u][:,v].astype(float)
    def images(shift):
        h=(t-T0-shift+P/2)%P-P/2; n=np.round((t-T0-shift-h)/P).astype(int); out=[]
        for k in np.unique(n):
            i=(n==k)&(np.abs(h)<.045); o=(n==k)&(np.abs(h)>.09)&(np.abs(h)<.46)
            if i.sum()<3 or min((o&(h<0)).sum(),(o&(h>0)).sum())<6: continue
            A=np.c_[np.ones(o.sum()),h[o]]; out.append((k,np.linalg.lstsq(A,Z[o],rcond=None)[0][0]+np.linalg.lstsq(A,Z[o],rcond=None)[0][1]*h[i].mean()-Z[i].mean(0)))
        return out
    fake=[im for j in np.linspace(.56,P-.56,21) for im in images(j)]; N=np.stack([a for _,a in fake]); s=1.4826*np.median(np.abs(N-np.median(N,0)),0); keep=(np.abs(N-np.median(N,0))/s).max(1)<7; cut=lambda L:[(k,a) for k,a in L if (np.abs(a)/s).max()<9]; N=N[keep]; K=np.cov(N.T); K+=np.eye(len(K))*np.trace(K)/len(K)*1e-3; I=np.linalg.inv(K); real=cut(images(0)); half=cut(images(P/2))
    d=np.mean([a for _,a in real],0); n=len(real); tm=lambda x,y: base(X[v]-x,Y[v]-y)@c*FL[TG]; m=tm(x0,y0); one=lambda a:float(m@I@a/(m@I@m)); e1=float((m@I@m)**-.5)
    st=[(i,float(tm_@I@d*n),float(tm_@I@tm_*n)) for i in range(len(G)) if SEP[i]<16 and G[i,2]<20.5 for tm_ in [tm(gx[i],gy[i])*FL[i]/FL[TG]]]
    A=np.zeros((len(GR),len(GR),2)); cd=np.cos(np.radians(DE))
    for a,de in enumerate(GR):
        for b,da in enumerate(GR): x,y=pos(RA+da/3600/cd,DE+de/3600); q=tm(float(x),float(y)); A[a,b]=(q@I@d*n,q@I@q*n)
    r2=np.hypot(X-x0,Y-y0)<4; return dict(Q=int(S[0][7]),stars=st,grid=A,real=[(int(k),one(a)) for k,a in real],half=[one(a) for _,a in half],fake=[one(a) for a in N],e1=e1,target_flux_vs_gaia=float(e[it]),shape_total=tot,fit_rms=float(np.std((M-mod)[r2])/np.median(M[r2])),check=chk,pix=[float(x0),float(y0)],n=n)
if __name__=='__main__':
    L=sorted({os.path.basename(f).split('-')[1].split('_')[0] for f in glob.glob(DIR+'/kplr100000939-*_lpd-targ.fits.gz')}); L=L[:int(os.environ.get('NQ','99'))]
    with ProcessPoolExecutor(int(os.environ.get('NP','2'))) as p: R=[]; [(R.append(r),print('Q%d: %d dips, star/Gaia %.2f, shape total %.2f, misfit %.1f%%, %d check stars'%(r['Q'],r['n'],r['target_flux_vs_gaia'],r['shape_total'],100*r['fit_rms'],len(r['check'])),flush=True)) for r in p.map(quarter,L)]
    np.save('which_star.npy',np.array(R,object),allow_pickle=True); out={}
    a=np.array([(k,x,r['e1'],r['Q']) for r in R for k,x in r['real']]); w=a[:,2]**-2.; z=lambda b:(float((b[:,1]*b[:,2]**-2.).sum()/(b[:,2]**-2.).sum()),float((b[:,2]**-2.).sum()**-.5)); h=np.array([(0,x,r['e1']) for r in R for x in r['half']]); F_=np.concatenate([np.array(r['fake'])/r['e1'] for r in R]); out['dips']=len(a); out['loss_ppm']=[round(1e6*x) for x in z(a)]; out['scatter_of_single_images']=round(float(F_.std()),3); out['fainter_than_average']=int((a[:,1]>0).sum()); out['odd_ppm']=[round(1e6*x) for x in z(a[a[:,0]%2==1])]; out['even_ppm']=[round(1e6*x) for x in z(a[a[:,0]%2==0])]; out['half_an_orbit_later_ppm']=[round(1e6*x) for x in z(h)]
    out['by_position_on_the_detector_ppm']={'season %d'%s:[round(1e6*x) for x in z(a[a[:,3]%4==s])] for s in range(4)}; out['by_quarter_ppm']={int(q):[round(1e6*x) for x in z(a[a[:,3]==q])] for q in np.unique(a[:,3])}
    T={}; [T.setdefault(i,[0,0]) for r in R for i,_,_ in r['stars']]
    for r in R:
        for i,x,y in r['stars']: T[i][0]+=x; T[i][1]+=y
    c={i:(x*x/y if x>0 else 0) for i,(x,y) in T.items()}; top=max(c.values()); out['stars']=[dict(sep=round(float(SEP[i]),1),G=round(float(G[i,2]),2),own_dip_percent=round(100*T[i][0]/T[i][1],3),sigma=round(c[i]**.5,1),chi2_worse=round(top-c[i],1)) for i in sorted(c,key=lambda i:-c[i])[:12]]
    def best(Rs): A=sum(r['grid'] for r in Rs); q=np.where(A[...,0]>0,A[...,0]**2/A[...,1],0); i,j=np.unravel_index(q.argmax(),q.shape); return float(GR[j]),float(GR[i]),float(q.max()),q
    e_,n_,q_,Q_=best(R); out['free_place']=dict(east=e_,north=n_,chi2_better_than_target=round(q_-c[TG],1)); rng=np.random.default_rng(1); b=np.array([best([R[k] for k in rng.integers(0,len(R),len(R))])[:2] for _ in range(300)]); out['quarters_drawn_again']=dict(east=[round(float(b[:,0].mean()),2),round(float(b[:,0].std()),2)],north=[round(float(b[:,1].mean()),2),round(float(b[:,1].std()),2)]); out['place_by_season']={s:best([r for r in R if r['Q']%4==s])[:2] for s in range(4)}
    k=np.array([(r['Q'],)+tuple(x) for r in R for x in r['check']]); out['check_stars']=dict(number=len(k),east_median=round(float(np.median(k[:,2])),2),north_median=round(float(np.median(k[:,3])),2),east_scatter=round(float(1.4826*np.median(np.abs(k[:,2]-np.median(k[:,2])))),2),north_scatter=round(float(1.4826*np.median(np.abs(k[:,3]-np.median(k[:,3])))),2))
    json.dump(out,open('which_star.json','w'),indent=1); print(json.dumps(out))
