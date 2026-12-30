"""measure_images.py <folder with the raw Kepler strips 100000941 and 100000931> : measures KIC 2437595 in the raw Kepler images, quarter by quarter.
1. Star shape: taken in every quarter from the cluster stars themselves (all Gaia stars in 33 x 33 pixels, one free-form shape of cubic splines; roundness is not assumed).
2. Dip images: for every transit the image in the dip is subtracted from a straight line in time through the images 2.4 to 11 hours before and after. The same at 28 other phases of the orbit; those give the noise and its correlation between pixels.
3. Light curve of the star: the strength of its shape in every single image.
Writes images_part0.npy (and further parts), which which_star.py and split.py read."""
import csv,glob,os,sys,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.interpolate import BSpline; from scipy.sparse import csr_matrix,vstack,kron,identity
P,T0,RA,DE=5.71162,131.440,290.2365543,37.7683814; HALF,GAP,OUT=.065,.10,.46; W=16; KN=np.arange(-6.5,6.51,.5); LIM=4.9; LAM=.001; NF=28; STRIPS=(100000941,100000931); DIR=sys.argv[1] if len(sys.argv)>1 else '.'
G=np.array([(float(r['ra']),float(r['dec']),float(r['phot_g_mean_mag'])) for r in csv.DictReader(open(os.environ.get('STARS','gaia_field.csv'))) if r['phot_g_mean_mag']]); G=G[(np.hypot((G[:,0]-RA)*np.cos(np.radians(DE)),G[:,1]-DE)<.035)&(G[:,2]<20.8)]
FL=1.74e5*10**(-.4*(G[:,2]-12)); SEP=3600*np.hypot((G[:,0]-RA)*np.cos(np.radians(DE)),G[:,1]-DE); TG=int(SEP.argmin())
def base(dx,dy):
    """cubic splines (columns) at the offsets dx, dy from a star; zero beyond LIM pixels"""
    dx,dy=np.ravel(dx),np.ravel(dy); ok=(np.abs(dx)<LIM)&(np.abs(dy)<LIM); n=len(KN)-4; i=np.flatnonzero(ok)
    if not len(i): return csr_matrix((len(dx),n*n))
    a=BSpline.design_matrix(dx[i],KN,3).toarray(); b=BSpline.design_matrix(dy[i],KN,3).toarray(); m=(a[:,:,None]*b[:,None,:]).reshape(len(i),-1); u,v=np.nonzero(m); return csr_matrix((m[u,v],(i[u],v)),shape=(len(dx),n*n))
def smooth(): n=len(KN)-4; D=np.diff(np.eye(n),2,axis=0); return np.vstack([np.kron(D,np.eye(n)),np.kron(np.eye(n),D)])
def quarter(s):
    S=[]
    for i in STRIPS:
        f='%s/kplr%d-%s_lpd-targ.fits.gz'%(DIR,i,s)
        if os.path.exists(f):
            with fits.open(f) as h: H=h[1].header; d=h[1].data; k=[k[5:] for k in H if k.startswith('TTYPE') and H[k]=='FLUX'][0]; S.append((int(H['1CRV%sP'%k]),int(H['2CRV%sP'%k]),np.array(d['FLUX'],np.float32),np.array(d['TIME'],float),np.array(d['QUALITY'],int),H,k,h[0].header['QUARTER']))
    H,k=S[0][5],S[0][6]; w=WCS(naxis=2); w.wcs.crpix=[H['1CRPX'+k],H['2CRPX'+k]]; w.wcs.crval=[H['1CRVL'+k],H['2CRVL'+k]]; w.wcs.cdelt=[H['1CDLT'+k],H['2CDLT'+k]]; w.wcs.pc=[[H['11PC'+k],H['12PC'+k]],[H['21PC'+k],H['22PC'+k]]]; w.wcs.ctype=['RA---TAN','DEC--TAN']
    pos=lambda r,d: np.array(w.wcs_world2pix(r,d,0)); x0,y0=(float(v) for v in pos(RA,DE)); cx,cy=int(round(x0)),int(round(y0)); t=S[0][3]; C=np.full((len(t),2*W+1,2*W+1),np.nan,np.float32)
    for c0,r0,F,*_ in S:
        ox,oy=c0-S[0][0],r0-S[0][1]
        for j in range(F.shape[1]):
            y=j+oy-(cy-W)
            if 0<=y<2*W+1:
                a=max(0,ox-(cx-W)); b=min(2*W+1,ox+F.shape[2]-(cx-W))
                if a<b: C[:,y,a:b]=F[:,j,a+cx-W-ox:b+cx-W-ox]
    good=np.isfinite(C).mean(0)>.5; ok=np.isfinite(t)&((S[0][4]&~(128|8192))==0)&np.isfinite(C[:,good]).all(1); t,C=t[ok],C[ok]; yy,xx=np.mgrid[cy-W:cy+W+1,cx-W:cx+W+1]; med=np.median(C[::3],0); gx,gy=pos(G[:,0],G[:,1])
    X,Y,M=xx[good].astype(float),yy[good].astype(float),med[good]; use=[i for i in range(len(G)) if abs(gx[i]-cx)<W+5 and abs(gy[i]-cy)<W+5]; B=vstack([base(X-gx[i],Y-gy[i]) for i in use]).tocsr(); NP=len(X); solve=lambda A,y: np.linalg.solve(A.T@A,A.T@y); f=FL[use].copy(); lin=np.c_[np.ones(NP),(X-cx)/W,(Y-cy)/W]; R=smooth(); wt=1/np.sqrt(np.maximum(M,20)+(.03*np.maximum(M,0))**2)
    for it in range(4):   # shape and brightnesses in turn; brightness held near Gaia's
        A=np.hstack([(kron(csr_matrix(f[None]),identity(NP),format='csr')@B).toarray(),lin]); sc=float(np.median(np.sqrt(((A[:,:-3]*wt[:,None])**2).sum(0)))); q=solve(np.vstack([A*wt[:,None],np.hstack([R*sc*LAM,np.zeros((len(R),3))]),np.hstack([np.eye(R.shape[1])*sc*LAM*.03,np.zeros((R.shape[1],3))])]),np.r_[M*wt,np.zeros(len(R)+R.shape[1])]); c,bg=q[:-3],q[-3:]
        E=(B@c).reshape(len(use),NP).T*FL[use]; e=solve(np.vstack([E*wt[:,None],np.eye(len(use))/.15]),np.r_[(M-lin@bg)*wt,np.ones(len(use))/.15]); f=FL[use]*np.clip(e,.3,2.5)
    mod=E@e+lin@bg; g=np.arange(-LIM+.1,LIM,.2); gg=np.meshgrid(g,g); tot=float((base(*gg)@c).sum()*.04); me=use.index(TG)
    chk=[]   # places of single stars found with the same shape, all others subtracted
    for n,i in enumerate(use):
        r=np.hypot(X-gx[i],Y-gy[i])<2.6; near=np.hypot(X-gx[i],Y-gy[i])<1.2
        if not(14.5<G[i,2]<18 and r.sum()>=18 and n!=me): continue
        o=E.copy(); o[:,n]=0
        if (o@e)[near].sum()>.35*(E[:,n]*e[n])[near].sum(): continue
        rest=(M-lin@bg-o@e)[r]; ww=wt[r]; p=np.zeros(2)
        for _ in range(6): m=lambda a,b: base(X[r]-gx[i]-a,Y[r]-gy[i]-b)@c*FL[i]; J=np.c_[m(*p),(m(p[0]+.05,p[1])-m(p[0]-.05,p[1]))/.1,(m(p[0],p[1]+.05)-m(p[0],p[1]-.05))/.1]; z=np.linalg.lstsq(J*ww[:,None],rest*ww,rcond=None)[0]; p+=np.clip(z[1:]/z[0],-.3,.3)
        a,b=w.wcs_pix2world(gx[i]+p[0],gy[i]+p[1],0); chk.append((float(G[i,2]),float((a-G[i,0])*3600*np.cos(np.radians(DE))),float((b-G[i,1])*3600)))
    v=np.hypot(X-x0,Y-y0)<4.3; Z=C[:,good][:,v].astype(float)
    def images(shift):
        h=(t-T0-shift+P/2)%P-P/2; n=np.round((t-T0-shift-h)/P).astype(int); out=[]
        for k in np.unique(n):
            i=(n==k)&(np.abs(h)<HALF); o=(n==k)&(np.abs(h)>GAP)&(np.abs(h)<OUT)
            if i.sum()<3 or min((o&(h<0)).sum(),(o&(h>0)).sum())<6: continue
            q=np.linalg.lstsq(np.c_[np.ones(o.sum()),h[o]],Z[o],rcond=None)[0]; out.append((k,q[0]+q[1]*h[i].mean()-Z[i].mean(0)))
        return out
    F_=[(j,k,im) for j,x in enumerate(np.linspace(.56,P-.56,NF)) for k,im in images(x)]; N=np.stack([a for _,_,a in F_]); s1=1.4826*np.median(np.abs(N-np.median(N,0)),0); keep=(np.abs(N-np.median(N,0))/s1).max(1)<7; cut=lambda L:[(k,a) for k,a in L if (np.abs(a)/s1).max()<9]; J=np.array([j for j,_,_ in F_])[keep]; N=N[keep]; K=np.cov(N.T); K+=np.eye(len(K))*np.trace(K)/len(K)*1e-3; I=np.linalg.inv(K); real=cut(images(0)); half=cut(images(P/2)); m=base(X[v]-x0,Y[v]-y0)@c*FL[TG]; lc=(Z-np.median(Z,0))@I@m/(m@I@m)
    e2=lambda x,y: np.array(w.wcs_pix2world(x,y,0)); ce=np.cos(np.radians(DE)); dx=pos(RA+1/3600/ce,DE)-pos(RA,DE); dy=pos(RA,DE+1/3600)-pos(RA,DE); r2=np.hypot(X-x0,Y-y0)<4; u=[i for i in range(len(G)) if SEP[i]<16 and G[i,2]<20.5]
    return dict(Q=int(S[0][7]),X=X[v]-x0,Y=Y[v]-y0,I=I,c=c,stars=[(i,float(gx[i]-x0),float(gy[i]-y0)) for i in u],jac=np.c_[dx,dy],real=real,half=half,fake=(J,N),t=t,lc=lc,shape_total=tot,target_flux_vs_gaia=float(e[me]),near_flux_vs_gaia=float(e[use.index(int(np.argsort(SEP)[1]))]),fit_rms=float(np.std((M-mod)[r2])/np.median(M[r2])),check=chk,flux_scatter=float(np.std(e)),pix=(x0,y0),edge=float(v.sum()/(np.pi*4.3**2)))
if __name__=='__main__':   # measure_images.py <folder> [part] [number of parts]; the parts can run side by side
    part,of=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,1); L=sorted({os.path.basename(f).split('-')[1].split('_')[0] for f in glob.glob(DIR+'/kplr%d-*_lpd-targ.fits.gz'%STRIPS[0])})[part::of]; R=[]
    for s in L: r=quarter(s); R.append(r); print('Q%d: %d dips, star/Gaia %.2f, near star/Gaia %.2f, shape total %.2f, misfit %.1f%%, %d check stars, pixels %.2f'%(r['Q'],len(r['real']),r['target_flux_vs_gaia'],r['near_flux_vs_gaia'],r['shape_total'],100*r['fit_rms'],len(r['check']),r['edge']),flush=True)
    np.save('images_part%d.npy'%part,np.array(R,object),allow_pickle=True)
