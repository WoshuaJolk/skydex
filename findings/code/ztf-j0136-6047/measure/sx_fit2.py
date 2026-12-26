"""gp.py BAND: independent re-measurement (sceptic1). SPHEREx cut-outs of the team, own star list, own halo model.
Halo of the bright star = radial profile m(r) x (1 + Gaussian process in DETECTOR offset, shared by all frames of a band) + a second, frame-private GP + noise that grows with the halo.
Generalised least squares; hyper-parameters by marginal likelihood. Free: target, 24 empty places on the ring (one at a time), single known stars (one at a time), position scan of the target, per pass."""
import os,sys,glob,pickle,warnings; os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1'); warnings.simplefilter('ignore')
import numpy as np,pandas as pd; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from scipy.linalg import cho_factor,cho_solve
T='./'; CAL='./cal/'
A,B=24.1652533,60.7990933; cd=np.cos(np.radians(B)); BRA,BDE=24.178162,60.800512
BANDS=[(.75,.9),(.9,1.12),(1.12,1.27),(1.27,1.42),(1.42,1.6),(1.6,1.9),(1.9,2.42),(2.42,3.0),(3.0,3.83),(3.83,4.1),(4.1,4.42),(4.42,4.7),(4.7,5.02)]; bi=int(sys.argv[1]); bi={5:10,0:12,2:9,4:11,10:5,12:0,9:2,11:4}.get(bi,bi); lo,hi=BANDS[bi]
ab=lambda m:3631e6*10**(-.4*m)
# --- own star list: Gaia positions, PS1 mean photometry, 2MASS where clean
g=pd.read_csv(T+'data/gaia90.tsv',sep='\t',comment='#')[2:].apply(pd.to_numeric,errors='coerce').dropna(subset=['RA_ICRS'])
p=pd.read_csv(T+'data/ps1mean60.csv').replace(-999,np.nan); p=p[p.nDetections>=5]; k=pd.read_csv(T+'data/tmass.csv')
S=[]
for r in g.itertuples():
    x,y=(r.RA_ICRS-A)*cd*3600,(r.DE_ICRS-B)*3600; s=np.hypot((p.raMean-r.RA_ICRS)*cd,p.decMean-r.DE_ICRS)*3600; m=p.loc[s.idxmin()] if s.min()<.6 else None; s2=np.hypot((k.ra-r.RA_ICRS)*cd,k.dec-r.DE_ICRS)*3600; q=k.loc[s2.idxmin()] if s2.min()<.8 else None
    S.append(dict(ra=r.RA_ICRS,de=r.DE_ICRS,x=x,y=y,G=r.Gmag,gg=m.gMeanPSFMag if m is not None else np.nan,ii=m.iMeanPSFMag if m is not None else np.nan,zz=m.zMeanPSFMag if m is not None else np.nan,J=q.j_m if q is not None else np.nan,H=q.h_m if q is not None else np.nan,K=q.k_m if q is not None else np.nan,cl=(q is not None and q.ph_qual[2] in 'AB' and 'c' not in str(q.cc_flg)),bp=r.BPmag-r.RPmag))
S=pd.DataFrame(S); S['sb']=np.hypot((S.ra-BRA)*cd,S.de-BDE)*3600; S['s']=np.hypot(S.x,S.y); TG=S.s.idxmin(); BS=S.sb.idxmin(); S['gi']=S.gg-S.ii
c=S.cl&(S.sb>35)&S.gi.notna()&(S.gi<3); rel={b:np.polyfit(S.gi[c],(S.zz-S[b])[c],1) for b in 'JHK'}
Lm=np.array([.752,.866,.962,1.235,1.662,2.159,3.35,4.6]); F=[]
for r in S.itertuples():
    if r.cl: J,H,K=r.J,r.H,r.K
    elif np.isfinite(r.gi) and np.isfinite(r.zz): J,H,K=[r.zz-np.polyval(rel[b],min(r.gi,3)) for b in 'JHK']
    elif np.isfinite(r.G) and np.isfinite(r.bp): J,H,K=r.G-(.2+.95*r.bp),r.G-(.2+1.35*r.bp),r.G-(.2+1.45*r.bp)
    else: J,H,K=r.G-1.8,r.G-2.4,r.G-2.55
    z=r.zz if np.isfinite(r.zz) else J+1.2; i=r.ii if np.isfinite(r.ii) else z+.25
    F.append([ab(i),ab(z),ab(z)*1.13,1594e6*10**(-.4*J),1024e6*10**(-.4*H),666.7e6*10**(-.4*K),309.5e6*10**(-.4*(K-.05)),171.8e6*10**(-.4*(K-.05))])
F=np.array(F); pred=lambda i,l: np.exp(np.interp(np.log(l),np.log(Lm),np.log(F[i])))
if bi==10: print('stars',len(S),'relations',{b:v.round(2).tolist() for b,v in rel.items()}); print(S.assign(F45=F[:,7])[S.s<20][['x','y','sb','G','gi','zz','K','cl','F45']].round(2).to_string())
_c={}
def cal(d):
    if d not in _c: e=fits.open(CAL+f'epsf_D{d}_spx_cal-epsf-v{2 if d==3 else 1}-2026-191.fits')[1].data; w=fits.open(CAL+f'spectral_wcs_D{d}_spx_cal-swcs-v5-2026-191.fits'); o=fits.open(CAL+f'solid_angle_pixel_map_D{d}_spx_cal-sapm-v3-2026-191.fits')[1].data; _c[d]=(np.array(e['EPSF']).reshape(-1,33,33).astype(float),np.array(e['XCENTER']),np.array(e['YCENTER']),w['CWAVE'].data.astype(float).copy(),o.astype(float).copy())
    return _c[d]
BAD=sum(1<<b for b in [0,1,2,6,7,9,10,11,14,15,17,19,20,22,23,24,25,26,27,28]); gr=np.arange(-14,15); X,Y=np.meshgrid(gr,gr); RI,RO=2.5,7.0; R=[]
for fn in sorted(glob.glob(T+'data/sx/*.pkl')):
    d=int(fn.split('D')[-1][0]) if False else None; r=pickle.load(open(fn,'rb')); d=r['det']
    if (d-1)//3!=(0 if hi<=2.42 else 1): continue
    yi,xi=min(max(int(round(r['y'])),0),2039),min(max(int(round(r['x'])),0),2039); lam=cal(d)[3][yi,xi]
    if not lo<=lam<hi: continue
    w=WCS(fits.Header.fromstring(r['hdr'])); xs,ys=w.all_world2pix(S.ra.values,S.de.values,0,quiet=True); bx,by=w.all_world2pix(BRA,BDE,0,quiet=True); E,xc,yc=cal(d)[:3]; e=E[np.argmin((xc-r['x'])**2+(yc-r['y'])**2)]
    im=r['im'].astype(float)*cal(d)[4][yi,xi]*23.5044; ok=((r['fl']&BAD)==0)&np.isfinite(im); fx,fy=xs-r['xi'],ys-r['yi']; b0,b1=float(bx)-r['xi'],float(by)-r['yi']
    R.append(dict(im=im,ok=ok,fx=fx,fy=fy,bx=b0,by=b1,lam=lam,w=w,e=e,xi=r['xi'],yi=r['yi'],mjd=r['mjd'],ps=0 if r['mjd']<60960 else 1 if r['mjd']<61170 else 2,ang=np.degrees(np.arctan2(fy[TG]-b1,fx[TG]-b0))))
P=lambda r,dx,dy: 25*map_coordinates(r['e'],[16+5*dy,16+5*dx],order=3,mode='constant',cval=0.)
lm=np.median([r['lam'] for r in R]); use=[i for i in S.index if i not in (TG,BS) and 7<S.sb[i]<70 and pred(i,lm)>8]
# --- radial profile and frame scale from star-subtracted, sky-subtracted frames
for r in R:
    I=r['im'].copy(); 
    for i in use: I-=pred(i,r['lam'])*P(r,X-r['fx'][i],Y-r['fy'][i])
    r['far']=np.hypot(X-r['bx'],Y-r['by']); u=r['ok']&(r['far']>10); r['sky']=np.median(I[u]) if u.sum()>40 else np.median(I[r['ok']&(r['far']>8)]); v=I[r['ok']&(r['far']>9)]; r['sd']=1.4826*np.median(np.abs(v-np.median(v))); r['I']=I-r['sky']; r['s']=1.
q=np.arange(2,10.1,.5)
for it in range(6):
    m=[]
    for a in q: z=np.concatenate([(r['I']/r['s'])[r['ok']&(np.abs(r['far']-a)<.5)&(np.hypot(X-r['fx'][TG],Y-r['fy'][TG])>1.8)] for r in R]); m.append(np.median(z) if len(z)>9 else np.nan)
    m=np.array(m); gd=np.isfinite(m); m=np.interp(q,q[gd],m[gd]); m=np.maximum(m,1.); mf=lambda f: np.exp(np.interp(f,q,np.log(m)))
    for r in R: u=r['ok']&(r['far']>RI)&(r['far']<6)&(np.hypot(X-r['fx'][TG],Y-r['fy'][TG])>1.8); h=mf(r['far'][u]); r['s']=(r['I'][u]*h).sum()/(h*h).sum()
    z=np.median([r['s'] for r in R]); 
    for r in R: r['s']/=z
# --- stack pixels
D=[];U=[];V=[];M0=[];FR=[];SD=[];PX=[]
for n,r in enumerate(R): u=r['ok']&(r['far']>RI)&(r['far']<RO); r['u']=u; D.append(r['im'][u]-r['sky']); U.append((X-r['bx'])[u]); V.append((Y-r['by'])[u]); M0.append(r['s']*mf(r['far'][u])); FR.append(np.full(u.sum(),n)); SD.append(np.full(u.sum(),r['sd']))
D,U,V,M0,FR,SD=map(np.concatenate,(D,U,V,M0,FR,SD)); N=len(D); U=U.astype('f4'); V=V.astype('f4'); d2=(U[:,None]-U[None])**2+(V[:,None]-V[None])**2; same=FR[:,None]==FR[None]; MM=(M0[:,None]*M0[None]).astype('f4')
col=lambda fxy: np.concatenate([P(r,(X-fxy[n][0])[r['u']],(Y-fxy[n][1])[r['u']]) for n,r in enumerate(R)])
lamf=np.array([r['lam'] for r in R])[FR]
def sky2pix(ox,oy): return [(float(a)-r['xi'],float(b)-r['yi']) for r in R for a,b in [r['w'].all_world2pix(A+ox/cd/3600,B+oy/3600,0,quiet=True)]]
CS=np.array([col([(r['fx'][i],r['fy'][i]) for r in R])*pred(i,lamf) for i in use]).T; CT=col([(r['fx'][TG],r['fy'][TG]) for r in R]); SK=np.zeros((N,len(R))); SK[np.arange(N),FR]=1.
pr=.35; C0=pr**2*CS@CS.T; C0+=same*200.**2; C0[np.arange(N),np.arange(N)]+=SD**2; y=D-M0-CS.sum(1)     # stars with 35% flux error, free sky per frame
best=None; grid=[(al,l,be,l2,ga) for al in (.2,.4) for l in (.8,1.2,1.8) for be in (.04,.1) for l2 in (1.,2.) for ga in (.02,.05)]
def cov(h):
    al,l,be,l2,ga=h; K=np.exp(-d2/(2*l**2)); K*=al**2; K2=np.exp(-d2/(2*l2**2)); K2*=be**2; K2+=.05**2; K2*=same; K+=K2; del K2; K*=MM; C=C0+K; C[np.arange(N),np.arange(N)]+=(ga*M0)**2; return C
def nll(h):
    L=cho_factor(cov(h),lower=True,overwrite_a=True); w=cho_solve(L,np.c_[y,CT]); a=CT@w[:,1]; f=CT@w[:,0]/a; r_=y-f*CT; return .5*(r_@(w[:,0]-f*w[:,1]))+np.log(np.diag(L[0])).sum(),f,a**-.5
sub=[(al,l,.1,1.,.02) for al in (.2,.4) for l in (.8,1.2,1.8)]; t=[(nll(h),h) for h in sub]; h=min(t,key=lambda z:z[0][0])[1]
t=[(nll(z),z) for z in [(h[0],h[1],be,l2,ga) for be in (.04,.1,.2) for l2 in (1.,2.) for ga in (.0,.03,.06)]]; b=min(t,key=lambda z:z[0][0]); h=b[1]; 
L=cho_factor(cov(h),lower=True,overwrite_a=True); 
G=lambda C: cho_solve(L,C); wy=G(y); wT=G(CT); aTT=CT@wT; bT=CT@wy; f0=bT/aTT; e0=aTT**-.5; chi=((y-f0*CT)@(wy-f0*wT))/(N-1)
def extra(C):  # joint fit target + one extra source
    w=G(C); a=C@w; c_=CT@w; b_=C@wy; det=aTT*a-c_**2; return (aTT*b_-c_*bT)/det,(aTT/det)**.5,(a*bT-c_*b_)/det
O=[dict(kind='target',key=0,f=f0,e=e0,pred=pred(TG,lm))]
R0=np.hypot((A-BRA)*cd*3600,(B-BDE)*3600); bxs,bys=(BRA-A)*cd*3600,(BDE-B)*3600; th=np.degrees(np.arctan2(-bys,-bxs)); 
for a in np.arange(20,341,8.):
    x_,y_=bxs+R0*np.cos(np.radians(th+a)),bys+R0*np.sin(np.radians(th+a)); near=max([pred(i,2.2) for i in use if np.hypot(S.x[i]-x_,S.y[i]-y_)<6]+[0]); z=extra(col(sky2pix(x_,y_))); O.append(dict(kind='null' if near<70 else 'nearstar',key=a,f=z[0],e=z[1],pred=near,ft=z[2]))
for j,i in enumerate(use):       # known stars set free
    if 12<S.sb[i]<45 and pred(i,lm)>60:
        c1=CS[:,j]/pred(i,lm); w=G(c1); a=c1@w; s0=1/(pr*pred(i,lm))**2; a2=a-0; # remove this star's prior by the Woodbury identity
        ap=a/(1-a/s0) if a<s0 else np.nan; fd=(c1@wy)/(1-a/s0)/ap if a<s0 else np.nan; O.append(dict(kind='star',key=round(S.sb[i],2),f=fd+pred(i,lm),e=ap**-.5,pred=pred(i,lm)))
for ps in range(3):
    c1=CT*(np.array([r['ps'] for r in R])[FR]==ps); c2=CT-c1; W=G(np.c_[c1,c2]); Am=np.c_[c1,c2].T@W; bv=np.c_[c1,c2].T@wy; C_=np.linalg.inv(Am); z=C_@bv; O.append(dict(kind='pass%d'%ps,key=ps,f=z[0],e=C_[0,0]**.5,pred=pred(TG,lm),ft=z[1]))
os.makedirs(T+'sceptic1/out',exist_ok=True); o=pd.DataFrame(O); o['band']=bi; o['lam']=lm; o.to_csv(T+f'sceptic1/out/gp{bi}.csv',index=False)
gx=np.arange(-10,10.1,2.); mp=np.zeros((len(gx),len(gx),2)); 
for iy,b_ in enumerate(gx):
    C=np.array([col(sky2pix(a_,b_)) for a_ in gx]).T; W=G(C); den=(C*W).sum(0); num=C.T@wy; mp[iy,:,0]=num/den; mp[iy,:,1]=num**2/den
np.save(T+f'sceptic1/out/map{bi}.npy',mp); k_=np.unravel_index(mp[:,:,1].argmax(),mp.shape[:2])
n=o[o.kind=='null']; st=o[(o.kind=='star')]; print(f"{lo}-{hi} n={len(R)} px={N} hyper {h} chi2/n {chi:.2f}  target {f0:.0f}+-{e0:.0f} (pre {pred(TG,lm):.0f}); nulls {len(n)}: mean {n.f.mean():.0f} sd {n.f.std():.0f} pull sd {(n.f/n.e).std():.2f} range {n.f.min():.0f}..{n.f.max():.0f}; stars {len(st)} diff med {(st.f-st.pred).median():.0f} rsd {1.4826*((st.f-st.pred)-(st.f-st.pred).median()).abs().median():.0f}; passes {[(round(z.f),round(z.e)) for z in o[o.kind.str.startswith('pass')].itertuples()]}; map peak dx {gx[k_[1]]:.0f} dy {gx[k_[0]]:.0f} dchi2 {mp[:,:,1].max():.0f} vs at target {mp[5,5,1]:.0f}; angles {sorted(set(int(round(r['ang']/5)*5) for r in R))}",flush=True)
