"""Tests T1 and T4: Spitzer 4.5 micron glow with the stars removed (2004 and 2012), Chandra X-ray images, their match and the motion.
    python3 images.py DATA_DIR     about 2 minutes, needs numpy, scipy, astropy
DATA_DIR must hold GLM_32050-0075_mosaic_I1..I4.fits (GLIMPSE I, 0.6 arcsec), GLM_32050-0110_mosaic_I1,I2.fits (Deep GLIMPSE, 0.6 arcsec),
both from IRSA, and the evt2 files of Chandra observations 5562, 9138, 19299, 19300, 20910, 20932 and 20933. Working files go to the current folder.
"""
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=sys.argv[1].rstrip("/")+"/"
import numpy as np,csv,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates as mc
D=DATA; P=(228.481750,-59.135833); C=(228.42,-59.005)
g=0.6/3600; cd=np.cos(np.radians(C[1])); nx,ny=1100,800
x=(np.arange(nx)-nx/2)*-g/cd+C[0]; y=(np.arange(ny)-ny/2)*g+C[1]; RA,DE=np.meshgrid(x,y); out={}
for n,f in {'04_1':'GLM_32050-0075_mosaic_I1','04_2':'GLM_32050-0075_mosaic_I2','04_3':'GLM_32050-0075_mosaic_I3','04_4':'GLM_32050-0075_mosaic_I4','12_1':'GLM_32050-0110_mosaic_I1','12_2':'GLM_32050-0110_mosaic_I2'}.items():
    h=fits.open(D+f+'.fits',memmap=True)[0]; w=WCS(h.header); from astropy.coordinates import SkyCoord
    c=SkyCoord(RA*1.,DE*1.,unit='deg'); X,Y=w.world_to_pixel(c); x0,x1,y0,y1=int(X.min())-3,int(X.max())+4,int(Y.min())-3,int(Y.max())+4
    im=np.array(h.data[max(y0,0):y1,max(x0,0):x1],'f8'); im[im==0]=np.nan; b=np.isfinite(im)
    v=mc(np.where(b,im,0),[Y-max(y0,0),X-max(x0,0)],order=3,cval=0); m=mc(b.astype(float),[Y-max(y0,0),X-max(x0,0)],order=1,cval=0); v[m<.99]=np.nan; out[n]=v.astype('f4'); print(n,h.header.get('DATE_OBS'),h.header['BUNIT'],np.isnan(v).mean(),np.nanmedian(v))
np.savez('irac.npz',x=x,y=y,**out)


# 4.5 um excess maps: I2 minus PSF-matched, colour-scaled I1 for both dates; star residuals suppressed by local colour from smooth-fit; plus the direct 2012-2004 difference
import numpy as np,csv
from scipy.ndimage import gaussian_filter as G, median_filter as M, maximum_filter as X
from scipy.signal import fftconvolve
z=np.load('irac.npz'); x,y=z['x'],z['y']; d={k:np.nan_to_num(z[k].astype(float),nan=np.nanmedian(z[k])) for k in z.files if k[0] in '01'}
bg=lambda I:I-G(M(I[::3,::3],15).repeat(3,0).repeat(3,1)[:I.shape[0],:I.shape[1]],4)
B={k:bg(v) for k,v in d.items()}
def match(ref,tgt,half=5,lam=1e-3,mask=None):
    # kernel K with ref*K ~ tgt, least squares over star pixels
    s=(ref>np.percentile(ref,80))&(ref<40)&(mask if mask is not None else True); yy,xx=np.nonzero(s); ok=(yy>half)&(xx>half)&(yy<ref.shape[0]-half-1)&(xx<ref.shape[1]-half-1); yy,xx=yy[ok],xx[ok]
    r=np.random.default_rng(0).permutation(len(yy))[:40000]; yy,xx=yy[r],xx[r]
    A=np.stack([ref[yy-j,xx-i] for j in range(-half,half+1) for i in range(-half,half+1)],1); b=tgt[yy,xx]; w=1/np.sqrt(.15**2+(.08*ref[yy,xx])**2)
    for _ in range(4):
        W=w[:,None]*A; k=np.linalg.solve(W.T@W+lam*np.trace(W.T@W)/A.shape[1]*np.eye(A.shape[1]),W.T@(w*b)); e=(b-A@k)*w; w=w*np.where(abs(e)>3*1.48*np.median(abs(e)),0.2,1)
    k=k.reshape(2*half+1,-1); return fftconvolve(ref,k,mode='same'),k
E={}
for t in ('04','12'):
    m,k=match(B[t+'_1'],B[t+'_2']); E[t]=B[t+'_2']-m; E['m'+t]=m; print(t,'kernel sum',k.sum())
m,k=match(B['04_2'],B['12_2']); E['diff']=B['12_2']-m; print('04->12',k.sum())
np.savez('excess.npz',x=x,y=y,**{k:v.astype('f4') for k,v in E.items()})


# Chandra: register and merge events, images
import numpy as np; from astropy.io import fits; from astropy.wcs import WCS
F={'5562':'acisf05562N004','9138':'acisf09138N003','19299':'acisf19299N002','19300':'acisf19300N002','20910':'acisf20910N002','20932':'acisf20932N002','20933':'acisf20933N002'}
O={}
for o,f in F.items():
    h=fits.open(DATA+f'{f}_evt2.fits.gz')['EVENTS']; H=h.header; c=[i for i in range(1,H['TFIELDS']+1) if H[f'TTYPE{i}'].lower()=='x'][0]
    w=WCS(naxis=2); w.wcs.crval=[H[f'TCRVL{c}'],H[f'TCRVL{c+1}']]; w.wcs.crpix=[H[f'TCRPX{c}'],H[f'TCRPX{c+1}']]; w.wcs.cdelt=[H[f'TCDLT{c}'],H[f'TCDLT{c+1}']]; w.wcs.ctype=['RA---TAN','DEC--TAN']
    d=h.data; s=(d['energy']>300)&(d['energy']<8000); ra,de=w.all_pix2world(d['x'][s],d['y'][s],1); k=(abs(ra-228.42)<.2)&(abs(de+59.0)<.1)
    O[o]=np.stack([ra[k],de[k],d['energy'][s][k],d['ccd_id'][s][k],d['chipx'][s][k],d['chipy'][s][k]],1).astype('f8'); print(o,H['DATE-OBS'],H['EXPOSURE'],H.get('CTI_APP'),k.sum(),flush=True)
np.savez('cx.npz',**O)


import numpy as np,csv; from scipy.ndimage import gaussian_filter as G, maximum_filter as X, uniform_filter as U
z=np.load('cx.npz'); P=(228.481750,-59.135833); cd=np.cos(np.radians(-59.05))
g=0.6; e=np.arange(210,-450,-g); n=np.arange(230,720,g); EX={'5562':29.6,'9138':59.,'19299':43.5,'19300':20.8,'20910':46.5,'20932':30.7,'20933':43.}
def img(obs,a,b):
    I=np.zeros((len(n)-1,len(e)-1))
    for o in obs:
        d=z[o]; s=(d[:,2]>a)&(d[:,2]<b); I+=np.histogram2d((d[s,1]-P[1])*3600,(d[s,0]-P[0])*cd*3600,[n,e[::-1]])[0][:,::-1]
    return I
L=['19299','19300','20910','20932','20933']; S={}
for t,o in {'05':['5562'],'08':['9138'],'18':L}.items():
    T=sum(EX[q] for q in o); S['s'+t]=img(o,800,1600)/T; S['h'+t]=img(o,2500,7000)/T
np.savez('cximg.npz',e=(e[1:]+e[:-1])/2,n=(n[1:]+n[:-1])/2,**S)


import numpy as np,csv; from scipy.ndimage import gaussian_filter as G, maximum_filter as X, map_coordinates as mc; from scipy.optimize import least_squares
P=(228.481750,-59.135833); cd=np.cos(np.radians(-59.05)); K=list(csv.DictReader(open(HERE+'/knots.csv')))
kE=np.array([(float(k['ra'])-P[0])*cd*3600 for k in K]); kN=np.array([(float(k['dec'])-P[1])*3600 for k in K]); nm=[k['knot'] for k in K]
c=np.load('cximg.npz'); T=213.6; I=c['s18']*184.5e3/1e3; I=c['s18']*184.5; yy,xx=np.mgrid[-17:18,-17:18]*.6; r=np.hypot(yy,xx); from scipy.signal import fftconvolve as F
src=F(I,(r<2).astype(float),'same'); ring=((r>6)&(r<10)); bk=F(I,ring.astype(float),'same')*(r<2).sum()/ring.sum(); bk=np.clip(bk,.3,None)
sn=(src-bk)/np.sqrt(bk+.0); snp=(src-bk)/np.sqrt(np.clip(src,1,None)); s=G(I,1/.6); pk=(s==X(s,7))&(snp>5); j=np.argwhere(pk); E,N=np.meshgrid(c['e'],c['n']); pE,pN=E[pk],N[pk]; R=np.hypot(pE,pN); pE2,pN2=pE*(1+.15*8/R),pN*(1+.15*8/R); print('X-ray knots',len(pE),'counts range',np.percentile(src[pk],[5,50,95]))
def sep(dx=0,dy=0): return np.array([np.hypot(pE2-(a+dx),pN2-(b+dy)).min() for a,b in zip(kE,kN)])
d=sep(); 
for n,q in zip(nm,d): i=np.argmin(np.hypot(pE2-kE[nm.index(n)],pN2-kN[nm.index(n)])); print(n,'%.1f'%q,'snr %.0f net %.0f; dE %.1f dN %.1f'%(snp[pk][i],(src-bk)[pk][i],pE2[i]-kE[nm.index(n)],pN2[i]-kN[nm.index(n)]))
rg=np.random.default_rng(1); a=rg.uniform(0,2*np.pi,1000); q=rg.uniform(15,60,1000); S=np.array([sep(u*np.cos(v),u*np.sin(v)) for u,v in zip(q,a)])
for lab,m in (('all',slice(None)),('CO 1-6',slice(0,6)),('A-C',slice(6,9))): n0=(d[m]<4).sum(); h=(S[:,m]<4).sum(1); print('T1',lab,'matched',n0,'chance mean %.2f p=%.3f'%(h.mean(),(h>=n0).mean()))
np.savez('xpk.npz',E=pE,N=pN,snr=snp[pk],net=(src-bk)[pk])
# T4
x=np.load('excess.npz'); ex=(x['x']-P[0])*cd*3600; ny=(x['y']-P[1])*3600; A04,A12=x['04'].astype(float),x['12'].astype(float); g=.6
S04,S12=G(A04,.9),G(A12,.9); h=15; Y,Xx=np.mgrid[-h:h+1,-h:h+1]; 
def shift(D,Tm,cy,cx,rad): # D ~ a*T(shifted by -d)+b ; returns displacement (E,N arcsec) from epoch04 to epoch12
    m=np.hypot(Y,Xx)*g<rad; t=lambda dy,dx: mc(Tm,[cy+Y[m]+dy,cx+Xx[m]+dx],order=1); best=None
    def f(p): return D[cy+Y[m],cx+Xx[m]]-p[2]*t(p[0],p[1])-p[3]
    for y0 in (-1.5,0,2,4):
        for x0 in (-3,0,3):
            o=least_squares(f,[y0,x0,1,0],bounds=([-8,-8,0,-5],[8,8,20,5]))
            if best is None or o.cost<best.cost: best=o
    p=best.x; return -p[1]*g,p[0]*g,p[2]   # x index grows to the west
out=[]
for i,n in enumerate(nm):
    cy0,cx0=int(np.argmin(abs(ny-kN[i]))),int(np.argmin(abs(ex-kE[i]))); w=G(A12,1.5)[cy0-14:cy0+15,cx0-14:cx0+15].copy(); q=np.hypot(*np.mgrid[-14:15,-14:15])*g; w[q>8]=-9; a,b=np.unravel_index(np.argmax(w),w.shape); cy,cx=cy0-14+a,cx0-14+b
    dE,dN,sc=shift(S04,S12,cy,cx,5); E0,N0=ex[cx],ny[cy]; R=np.hypot(E0,N0); 
    # injection of the 2012 knot, scaled, in blank 2004 places
    tpl=np.where(np.hypot(Y,Xx)*g<6,S12[cy-h:cy+h+1,cx-h:cx+h+1],0); L=[]; rg=np.random.default_rng(i); blk=G(abs(x['m04'].astype(float)),2)
    while len(L)<60:
        u,v=rg.integers(150,650),rg.integers(150,950)
        if blk[u-8:u+9,v-8:v+9].max()>1.0 or abs(S12[u-8:u+9,v-8:v+9]).max()>.25: continue
        D=S04[u-h:u+h+1,v-h:v+h+1]+max(sc,.05)*tpl; big=np.zeros((2*h+1,)*2); 
        DD=np.pad(D,20,constant_values=0); TT=np.pad(tpl,20); L.append(shift(DD,TT,h+20,h+20,5)[:2])
    L=np.array(L); sd=1.48*np.median(abs(L-np.median(L,0)),0); flux12=S12[cy+Y,cx+Xx][np.hypot(Y,Xx)*g<3].sum(); 
    noise=np.std([S04[u:u+h,v:v+h][:10,:10].sum()*.785 for u,v in rg.integers(100,600,(200,2))]); sn4=sc*flux12/ (1.48*np.median(abs(np.array([S04[u+Y,v+Xx][np.hypot(Y,Xx)*g<3].sum() for u,v in rg.integers(100,650,(300,2))]))))
    rad=(dE*E0+dN*N0)/R; tan=(dE*N0-dN*E0)/R; dt=8.14; er=np.hypot(sd[0]*E0/R,sd[1]*N0/R); et=np.hypot(sd[0]*N0/R,sd[1]*E0/R)
    out.append((n,E0,N0,rad/dt,er/dt,tan/dt,et/dt,sc,sn4)); print(n,'E %.1f N %.1f  motion/yr radial %.3f+-%.3f sideways %.3f+-%.3f  flux04/12 %.2f SN04 %.1f'%out[-1][1:])
u=[o for o in out if o[8]>5]; wr=np.array([o[3] for o in u]),np.array([o[4] for o in u]); wt=np.array([o[5] for o in u]),np.array([o[6] for o in u])
for l,(v,e) in (('radial',wr),('sideways',wt)): w=1/e**2; m=(v*w).sum()/w.sum(); print('T4',l,len(v),'mean %.3f +- %.3f, scatter-based err %.3f'%(m,w.sum()**-.5,np.std(v,ddof=1)/len(v)**.5))
