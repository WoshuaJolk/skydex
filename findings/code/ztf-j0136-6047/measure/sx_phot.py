"""sx_phot.py: SPHEREx photometry of ZTF J0136+6047 (2025-08, 2026-01, 2026-08) beside a K-band 6 mag star 3.8 pixels away. Per frame: 1) subtract catalogued neighbours (blackbody fits to PS1+2MASS, SPHEREx star shape); 2) subtract the bright star's halo as the frame's own
azimuthal profile; 3) fit star shape + plane inside 2.3 pixels at the target, at control places on the same ring, at the same places with an implanted pre-fade star, and at field stars. -> data/sx_phot.csv"""
import sys,glob,pickle,warnings,numpy as np,pandas as pd; warnings.simplefilter('ignore'); from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from scipy.optimize import least_squares
T='./'; CAL='./cal/'; A,B=24.1652533,60.7990933; cd=np.cos(np.radians(B)); BR=(24.178162,60.800512)
BADBITS=[0,1,2,6,7,9,10,11,14,15,17,19,20,22,23,24,25,26,27,28]; MASK=sum(1<<b for b in BADBITS); _c={}
def cal(d):
    if d not in _c: e=fits.open(CAL+f'epsf_D{d}_spx_cal-epsf-v{2 if d==3 else 1}-2026-191.fits')[1].data; w=fits.open(CAL+f'spectral_wcs_D{d}_spx_cal-swcs-v5-2026-191.fits'); o=fits.open(CAL+f'solid_angle_pixel_map_D{d}_spx_cal-sapm-v3-2026-191.fits')[1].data; _c[d]=(np.array(e['EPSF']).reshape(-1,33,33).astype(float),np.array(e['XCENTER']),np.array(e['YCENTER']),w['CWAVE'].data[::8,::8].astype(float),o[::8,::8].astype(float))
    return _c[d]
def psf(d,x,y,dx,dy): P,xc,yc,*_=cal(d); return 25*map_coordinates(P[np.argmin((xc-x)**2+(yc-y)**2)],[16+5*dy,16+5*dx],order=3,mode='constant',cval=0.)
# source list: PS1 means + 2MASS within 90 arcsec, blackbody (colour temperature, amplitude) to extrapolate
p=pd.read_csv(T+'data/ps1mean60.csv').replace(-999,np.nan); p=p[p.nDetections>=5]; k=pd.read_csv(T+'data/tmass.csv'); L=np.array([.481,.617,.752,.866,.962,1.235,1.662,2.159]); S=[]; used=set()
def bbnu(l,t): return 1/l**3/np.expm1(np.clip(14387.8/(l*t),1e-9,600))
def fitbb(l,f):
    best=None
    for t in np.geomspace(1500,9000,60): m=bbnu(l,t); a=(f*m/f**2).sum()/(m*m/f**2).sum(); c=((f-a*m)**2/f**2).sum(); best=(c,a,t) if best is None or c<best[0] else best
    return best[1],best[2]
for r in p.itertuples():
    f=[3631e6*10**(-.4*getattr(r,b+'MeanPSFMag')) for b in 'grizy']; s=np.hypot((k.ra-r.raMean)*cd,k.dec-r.decMean)*3600; j=s.idxmin(); f+= [z*1e6*10**(-.4*m) for z,m in zip((1594,1024,666.7),(k.j_m[j],k.h_m[j],k.k_m[j]))] if s[j]<1.2 and j not in used else [np.nan]*3
    if s[j]<1.2: used.add(j)
    f=np.array(f); u=np.isfinite(f)&(L>.7) if np.isfinite(f[2:]).sum()>=2 else np.isfinite(f)
    if u.sum()<2: continue
    a,t=fitbb(L[u],f[u]); S.append(dict(ra=r.raMean,de=r.decMean,a=a,t=t,K=k.k_m[j] if s[j]<1.2 else np.nan,J=k.j_m[j] if s[j]<1.2 else np.nan,H=k.h_m[j] if s[j]<1.2 else np.nan))
for j in range(len(k)):
    if j in used: continue
    if min(np.hypot((q['ra']-k.ra[j])*cd,q['de']-k.dec[j])*3600 for q in S)<1.2: continue
    f=np.array([1594e6*10**(-.4*k.j_m[j]),1024e6*10**(-.4*k.h_m[j]),666.7e6*10**(-.4*k.k_m[j])]); u=np.isfinite(f); a,t=fitbb(L[5:][u],f[u]); S.append(dict(ra=k.ra[j],de=k.dec[j],a=a,t=t,K=k.k_m[j],J=k.j_m[j],H=k.h_m[j]))
S=pd.DataFrame(S); S['sep']=np.hypot((S.ra-A)*cd,S.de-B)*3600; S['sb']=np.hypot((S.ra-BR[0])*cd,S.de-BR[1])*3600; TG=S.sep.idxmin(); BS=S.sb.idxmin(); S['K22']=[a*bbnu(2.2,t) for a,t in zip(S.a,S.t)]
SED_L=np.array([.752,.866,.962,1.235,1.662,2.159,3.35,4.6]); SED_F=np.array([3631e6*10**(-.4*17.388),3631e6*10**(-.4*17.174),3631e6*10**(-.4*16.957),1594e6*10**(-.4*15.981),1024e6*10**(-.4*15.583),666.7e6*10**(-.4*15.527),210.,115.]); PRE=lambda l: np.exp(np.interp(np.log(l),np.log(SED_L),np.log(SED_F)))
FS=[i for i in S.index if i not in (TG,BS) and 12.5<S.K[i]<14.6 and S.sb[i]>35 and not ((np.hypot((S.ra-S.ra[i])*cd,S.de-S.de[i])*3600<14)&(S.K22>.15*S.K22[i])&(S.index!=i)).any()]
FMIN,HF=2.7,.15; G=np.arange(-14,15); X,Y=np.meshgrid(G,G)
def run(fn):
    r=pickle.load(open(fn,'rb')); d=r['det']; h=fits.Header.fromstring(r['hdr']); w=WCS(h); xs,ys=w.all_world2pix(S.ra.values,S.de.values,0,quiet=True); fx,fy=xs-r['xi'],ys-r['yi']; im=r['im'].astype(float); bad=((r['fl']&MASK)!=0)|~np.isfinite(im); xi,yi=min(max(int(r['x']),0),2039),min(max(int(r['y']),0),2039); lam=cal(d)[3][min(yi//8,254),min(xi//8,254)]; om=cal(d)[4][min(yi//8,254),min(xi//8,254)]*23.5044
    F=np.array([a*bbnu(lam,t) for a,t in zip(S.a,S.t)]); I=im.copy(); far=np.hypot(X-fx[BS],Y-fy[BS])
    for i in S.index:
        if i in (TG,BS) or max(abs(fx[i]),abs(fy[i]))>18: continue
        I=I-F[i]/om*psf(d,r['x'],r['y'],X-fx[i],Y-fy[i])
    ok=~bad; sky=np.median(I[ok&(far>8)]) if (ok&(far>8)).sum()>50 else np.nanmedian(I); I=I-sky; v=I[ok&(far>8)]; sd=1.4826*np.median(np.abs(v-np.median(v)))
    # halo: azimuthal median profile of the residual, radial step 0.5 pixel, target masked
    dt=np.hypot(X,Y); q=np.arange(1.5,10.1,.5); pr=[]; 
    for a in q: u=ok&(np.abs(far-a)<.6)&(np.hypot(X-fx[TG],Y-fy[TG])>1.8); pr.append(np.median(I[u]) if u.sum()>=5 else np.nan)
    pr=np.array(pr); g=np.isfinite(pr)&(pr>0); 
    if g.sum()<8: return None
    halo=np.where(far<10,np.exp(np.interp(far,q[g],np.log(pr[g]))),0); J=I-halo
    def meas(J,x0,y0,rad=2.3):
        u=ok&(np.hypot(X-x0,Y-y0)<rad)&(far>FMIN); P=psf(d,r['x'],r['y'],X-x0,Y-y0)
        if u.sum()<9 or P[~(ok&(far>FMIN))].sum()>.3: return np.nan,np.nan
        var=sd**2+(HF*halo[u])**2; M=np.array([P[u],np.ones(u.sum()),X[u]-x0,Y[u]-y0]); N=(M/var)@M.T; c=np.linalg.solve(N,(M/var)@J[u]); return c[0]*om,np.sqrt(np.linalg.inv(N)[0,0])*om
    m=dict(det=d,mjd=r['mjd'],lam=lam,file=r['key'],sd=sd*om,x=r['x'],y=r['y'],pabs=np.degrees(np.arctan2(fy[TG]-fy[BS],fx[TG]-fx[BS])),haloT=map_coordinates(halo,[[fy[TG]+14],[fx[TG]+14]],order=1)[0]*om); O=[]
    f,e=meas(J,fx[TG],fy[TG]); O.append(dict(kind='target',i=0,f=f,e=e,pred=PRE(lam),**m)); R0=np.hypot(fx[TG]-fx[BS],fy[TG]-fy[BS]); t0=np.arctan2(fy[TG]-fy[BS],fx[TG]-fx[BS])
    for n,a in enumerate(np.radians(np.arange(40,321,20))):
        x0,y0=fx[BS]+R0*np.cos(t0+a),fy[BS]+R0*np.sin(t0+a); near=(np.hypot(fx-x0,fy-y0)<1.7)&(F>.35*PRE(lam)); near[BS]=False
        if near.any() or max(abs(x0),abs(y0))>12: continue
        f,e=meas(J,x0,y0); O.append(dict(kind='ring',i=n,f=f,e=e,pred=0.,**m)); f,e=meas(J+PRE(lam)/om*psf(d,r['x'],r['y'],X-x0,Y-y0),x0,y0); O.append(dict(kind='plant',i=n,f=f,e=e,pred=PRE(lam),**m))
    for i in FS:
        if max(abs(fx[i]),abs(fy[i]))>11.5: continue
        f,e=meas(J+F[i]/om*psf(d,r['x'],r['y'],X-fx[i],Y-fy[i]),fx[i],fy[i]); O.append(dict(kind='field',i=i,f=f,e=e,pred=F[i],**m))
    return O
if __name__=='__main__':
    print('sources',len(S),'field stars',len(FS)); print(S[S.sep<20].round(2).to_string()); O=[]; 
    for n,f in enumerate(sorted(glob.glob(T+'data/sx/*.pkl'))):
        try: o=run(f)
        except Exception as e: print(f[-60:],repr(e)[:100]); continue
        if o: O+=o
    d=pd.DataFrame(O); d.to_csv(T+'data/sx_phot.csv',index=False); print(len(d),d.file.nunique(),'frames')
