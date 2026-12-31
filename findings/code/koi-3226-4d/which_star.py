"""Where on the sky does a WEAK repeating dip come from?  All quarters fitted together with one common offset from the star; errors from FAKE dips of the same size put on the star at other times.
which_star.py KIC RA Dec P t0 Dh [other P:t0:Dh to cut out ...]   (version 3: as version 2, but the shift and width of the star images are fitted continuously, not in steps of 0.1 pixel)"""
import os; [os.environ.setdefault(k,'1') for k in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]
import sys,gzip,io,urllib.request,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from concurrent.futures import ThreadPoolExecutor
TS=dict(zip(range(19),["2009131105131","2009166043257","2009259160929","2009350155506","2010078095331","2010174085026","2010265121752","2010355172524","2011073133259","2011177032512","2011271113734","2012004120508","2012088054726","2012179063303","2012277125453","2013011073258","2013098041711","2013131215648","2010009091648"])); K=int(sys.argv[1]); RA,DE,P,t0,Dh=map(float,sys.argv[2:7]); OT=[tuple(map(float,a.split(':'))) for a in sys.argv[7:]]
def get(q):
    f=f'pixels/{K:09d}_q{q}.fits.gz'
    if not os.path.exists(f) or os.path.getsize(f)<20000:
        er=''
        for k in([q,18] if q==4 else [q]):
            try: b=urllib.request.urlopen(urllib.request.Request(f'https://stpubdata.s3.amazonaws.com/kepler/public/target_pixel_files/{K:09d}'[:-5]+f'/{K:09d}/kplr{K:09d}-{TS[k]}_lpd-targ.fits.gz',headers={'User-Agent':'python-research'}),timeout=60).read(); open(f,'wb').write(b); return q,len(b)
            except Exception as x: er=repr(x)[:60]
        return q,er
    return q,os.path.getsize(f)
with ThreadPoolExecutor(2) as ex: got=list(ex.map(get,range(1,18)))
print('quarters missing:',[g for g in got if isinstance(g[1],str)])
os.makedirs('pixels',exist_ok=True); GA=[(RA,DE,0.,0.)]
def gaia():
    f='gaia_stars.tsv'
    if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(f'http://vizier.idia.ac.za/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c={RA}+{DE:+}&-c.rs=22&-out=RA_ICRS,DE_ICRS,Gmag,_r&-sort=_r&-out.max=60',headers={'User-Agent':'python-research'}),timeout=60).read())
    L=[l.split('\t') for l in open(f,encoding='utf8') if l[:1].isdigit()]; return [tuple(float(x) if x.strip() else 99. for x in l[:4]) for l in L if len(l)>=4]
GA=[g for g in gaia() if g[2]<20.5]; print('stars:',' | '.join('%d: G %.1f at %.1f E %.1f N'%(i,g[2],(g[0]-RA)*np.cos(np.radians(DE))*3600,(g[1]-DE)*3600) for i,g in enumerate(GA)))
data=[]
for q,s in got:
    if isinstance(s,str): continue
    try: h=fits.open(io.BytesIO(gzip.decompress(open(f'pixels/{K:09d}_q{q}.fits.gz','rb').read())))
    except Exception as x: print(q,repr(x)[:60]); continue
    d=h[1].data; t=np.array(d['TIME'],float); F=np.array(d['FLUX'],float); QU=np.array(d['QUALITY']); ap=np.array(h[2].data); ok=np.isfinite(t)&((QU&(1|2|4|8|32|64|256|32768|65536))==0); t,F=t[ok],F[ok]; use=(ap>0)&(np.isfinite(F).mean(0)>.9); hd=h[1].header; w=WCS(naxis=2); w.wcs.crpix=[hd['1CRPX5'],hd['2CRPX5']]; w.wcs.crval=[hd['1CRVL5'],hd['2CRVL5']]; w.wcs.cdelt=[hd['1CDLT5'],hd['2CDLT5']]; w.wcs.pc=[[hd['11PC5'],hd['12PC5']],[hd['21PC5'],hd['22PC5']]]; w.wcs.ctype=['RA---TAN','DEC--TAN']
    F=np.where(np.isfinite(F),F,np.nanmedian(F,0)); star=np.nanmedian(F,0); ny,nx=ap.shape; yy,xx=np.mgrid[:ny,:nx]; tx,ty=w.wcs_world2pix([(RA,DE)],0)[0]
    # star image: all Gaia stars as round Gaussians + constant, common shift and width
    P2=np.array([w.wcs_world2pix([(g[0],g[1])],0)[0] for g in GA]); o=use&(np.hypot(xx-tx,yy-ty)<4.2); best=None; from scipy.optimize import nnls
    W=1/np.hypot(.03*np.abs(star[o]),10.)
    def model(v):
        dx,dy,sg=v; G=np.stack([np.exp(-((xx[o]-p[0]-dx)**2+(yy[o]-p[1]-dy)**2)/2/sg**2) for p in P2]+[np.ones(o.sum())],1)*W[:,None]; return nnls(G,star[o]*W)
    for sg in (.5,.6,.7,.85):
        for dx in np.arange(-.6,.61,.2):
            for dy in np.arange(-.6,.61,.2):
                c,r=model((dx,dy,sg))
                if best is None or r<best[0]: best=(r,dx,dy,sg,c)
    from scipy.optimize import minimize,minimize_scalar
    if os.environ.get('WCSONLY'):   # place of the stars from the header alone; only the width is fitted (for fields with a much brighter neighbour)
        sg=min(np.arange(.45,1.01,.025),key=lambda g:model((0.,0.,g))[1]); c,r=model((0.,0.,sg)); best=(r,0.,0.,sg,c)
    else:
        m_=minimize(lambda v:model(v)[1] if .35<v[2]<1.3 and abs(v[0])<.9 and abs(v[1])<.9 else 1e9,best[1:4],method='Nelder-Mead',options=dict(xatol=.003,fatol=1e-4,maxiter=200,initial_simplex=np.array(best[1:4])+np.array([[0,0,0],[.07,0,0],[0,.07,0],[0,0,.04]]))); c,r=model(m_.x); best=(r,*m_.x,c)
    cd=w.pixel_scale_matrix*3600; inv=np.linalg.inv(cd); amp=max(best[4][0],1e-3); data.append(dict(q=q,t=t,Y=F[:,use],xx=xx[use],yy=yy[use],sx=tx+best[1],sy=ty+best[2],sg=best[3],amp=amp,inv=inv,inap=(ap[use]&2)>0,am=best[4][:-1])); print('Q%d width %.2f shift %.2f %.2f; brightness of the stars (e/s, peak):'%(q,best[3],best[1],best[2]),' '.join('%.0f'%v for v in best[4][:-1]),'| pixels in NASA mask %d'%((ap&2)>0).sum())
WV=np.load(os.environ['WAVE']) if os.environ.get('WAVE') else None   # version 4: the star's own waves (from the cleaned light curve) are fitted to every pixel and removed
def clean(D,P,t0):
    """each pixel: own slow changes removed with a running mean that skips the dip"""
    t,Y=D['t'],D['Y']
    if WV is not None: Y=np.c_[Y,np.interp(t,WV['t'],np.where(np.isfinite(WV['w'])&WV['ok'],WV['w'],0.))]
    x=(t-t0+P/2)%P-P/2; hole=np.abs(x)<.6*Dh/24+.02
    for a,b,c in OT: hole|=np.abs((t-b+a/2)%a-a/2)<.6*c/24+.02
    half=max(24,int(1.6*Dh*2.04)); g=(~hole).astype(float); C=np.cumsum(np.vstack([np.zeros((1,Y.shape[1])),Y*g[:,None]]),0); N=np.concatenate([[0],np.cumsum(g)]); n=len(t); i0=np.clip(np.arange(n)-half,0,n); i1=np.clip(np.arange(n)+half+1,0,n); m=N[i1]-N[i0]; B=(C[i1]-C[i0])/np.maximum(m,1)[:,None]; B[m<half*.5]=np.nan; Z=Y-B
    if WV is None: return Z,x,hole
    k=~hole&np.isfinite(Z).all(1); w=Z[:,-1]; Z=Z[:,:-1]; return Z-w[:,None]*((w[k]@Z[k])/max(w[k]@w[k],1e-9))[None],x,hole
GR=np.arange(-14,14.01,.5)
def solve(P,t0,fake=0.):
    """chi2 map over a common sky offset, common relative depth"""
    num=np.zeros((len(GR),len(GR))); den=np.zeros_like(num); tot=0.; used=0
    for D in data:
        Z,x,hole=clean(D,P,t0); intr=np.abs(x)<.45*Dh/24
        for a,b,c in OT: intr&=~(np.abs((D['t']-b+a/2)%a-a/2)<.6*c/24+.02)
        if fake: Z=Z-fake*D['amp']*np.exp(-((D['xx']-D['sx'])**2+(D['yy']-D['sy'])**2)/2/D['sg']**2)[None]*intr[:,None]
        good=np.isfinite(Z).all(1); tt=np.nansum(Z[:,D['inap']],1); s=1.4826*np.nanmedian(np.abs(tt[good]-np.nanmedian(tt[good]))); good&=np.abs(tt)<5*s+fake*D['amp']*20; i=good&intr; o=good&~hole
        if i.sum()<3: continue
        used+=1; im=Z[o].mean(0)-Z[i].mean(0); 
        # noise of the difference image from blocks as long as the transit
        L=max(2,int(Dh*2.04*.9)); k=o.sum()//L; bl=Z[o][:k*L].reshape(k,L,-1).mean(1); ntr=max(1,i.sum()/L); C=np.cov(bl.T)/ntr; C+=np.diag(np.full(len(C),1e-3*np.trace(C)/len(C)+(.02*np.abs(im).max())**2)); Ci=np.linalg.inv(C); tot+=im@Ci@im
        for a,e in enumerate(GR):
            for b,nn in enumerate(GR):
                dx,dy=D['inv']@np.array([e,nn]); G=D['amp']*np.exp(-((D['xx']-D['sx']-dx)**2+(D['yy']-D['sy']-dy)**2)/2/D['sg']**2); w=Ci@G; num[a,b]+=w@im; den[a,b]+=w@G
    dep=num/den; gain=np.where(dep>0,num**2/den,0); j=np.unravel_index(gain.argmax(),gain.shape); c=len(GR)//2; globals().__setitem__('DEP',dep if not fake else DEP); return GR[j[0]],GR[j[1]],dep[j],gain[j],gain[c,c],dep[c,c],used,gain
E0,N0,d,g,g0,d0,u,G=solve(P,t0); PP=np.exp(.5*(G-G.max())); PP/=PP.sum(); me=(PP.sum(1)*GR).sum(); mn=(PP.sum(0)*GR).sum(); se=np.sqrt((PP.sum(1)*(GR-me)**2).sum()); sn=np.sqrt((PP.sum(0)*(GR-mn)**2).sum())
print('quarters used',u,'| best place %.1f E %.1f N, depth %.0f ppm, strength %.1f | on the star: depth %.0f ppm, strength %.1f | mean place %.1f+-%.1f E %.1f+-%.1f N | loss of fit on the star: %.1f'%(E0,N0,d*1e6,g**.5,d0*1e6,np.sign(d0)*g0**.5,me,se,mn,sn,g-g0))
for i,gs in enumerate(GA):
    e,n=(gs[0]-RA)*np.cos(np.radians(DE))*3600,(gs[1]-DE)*3600
    if abs(e)<14 and abs(n)<14: a,b=np.abs(GR-e).argmin(),np.abs(GR-n).argmin(); r=np.median([D['am'][i]/D['am'][0] if D['am'][0]>1 else np.nan for D in data]); print('  star %d (G %.1f, %.1f E %.1f N): loss of fit %.1f, needed dimming of that star %.3f %%'%(i,gs[2],e,n,G.max()-G[a,b],100*DEP[a,b]*(10**(-.4*(GA[0][2]-gs[2])))))
for z_ in os.environ.get('AT','').split():
    e,n=map(float,z_.split(':')); i_,j_=np.abs(GR-e).argmin(),np.abs(GR-n).argmin(); print('  at %.1f E %.1f N: loss of fit %.1f, depth there %.0f ppm of the target'%(e,n,G.max()-G[i_,j_],1e6*DEP[i_,j_]))
rng=np.random.default_rng(5); R=[]
for k in range(int(os.environ.get('NF','24'))):
    ph=t0+P*rng.uniform(.08,.92); e,n,dd,gg,gg0,dd0,_,_=solve(P,ph,fake=max(d0,2e-5)); R.append((e,n,gg-gg0,dd0*1e6,gg0**.5))
R=np.array(R); print('FAKE dips on the star at other times: loss of fit on the star, sorted:',' '.join('%.1f'%x for x in np.sort(R[:,2])[::-1][:12]),'| share larger than the real one %.2f | distance found: median %.1f, 90%% %.1f arcsec (real %.1f) | depth found %.0f+-%.0f, strength %.1f'%((R[:,2]>=g-g0).mean(),np.median(np.hypot(R[:,0],R[:,1])),np.percentile(np.hypot(R[:,0],R[:,1]),90),np.hypot(E0,N0),R[:,3].mean(),R[:,3].std(),R[:,4].mean()))
