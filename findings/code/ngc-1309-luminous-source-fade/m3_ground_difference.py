# Measurement 3, ground-based images: python m3_ground_difference.py r|i|z. DECam detectors as images/decam/<date>_<band>.npz (im, header, magzero, exptime), CFHT as images/cfht/<number>.fits
# own ground-based difference photometry (delta-function kernel, different from the team's gaussian-basis one). usage: ground.py band ; every target minus every reference in groups
import sys, glob, numpy as np, warnings, json
from astropy.io import fits; from astropy.wcs import WCS; from scipy import ndimage as nd, optimize as op
warnings.filterwarnings('ignore'); RA,DEC=50.527596,-15.410719; ST=0.26; H=330; N=2*H+1; band=sys.argv[1]; q=(np.arange(N)-H)*ST; X,Y=np.meshgrid(q,q); R=np.hypot(X,Y)
MD=(-57.487,-56.843)      # isolated M dwarf (PS1 r 20.15 i 18.06 z 17.14): shape and scale star
def grid(im,w,k):
    x,y=w.wcs_world2pix(RA+X/3600/np.cos(np.radians(DEC)),DEC+Y/3600,0); bad=~np.isfinite(im)|(im<=0); im=np.where(bad,np.nanmedian(im),im); a=nd.map_coordinates(im,[y,x],order=3,cval=np.nan); b=nd.map_coordinates(bad.astype(float),[y,x],order=1,cval=1)>0.05; a[b]=np.nan; return (a-np.nanpercentile(a,15))*k
def load(b):
    D=[]
    for f in sorted(glob.glob(f'images/decam/*_{b}.npz')):
        z=np.load(f); h=fits.Header.fromstring(str(z['header'])); w=WCS(h); px=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; D.append(dict(n=f.split('/')[-1][:15],zp=float(z['magzero']),et=float(z['exptime']),a=grid(z['im'].astype(float),w,10**(-0.4*(float(z['magzero'])-23.9))*(ST/px)**2)))
    if b=='r':
        for n in range(2628223,2628228):
            best=None
            for e in fits.open(f'images/cfht/{n}.fits'):
                if e.data is None or e.data.ndim!=2: continue
                w=WCS(e.header); px=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; a=grid(e.data.astype(float),w,10**(-0.4*(e.header['PHOT_C']+2.5*np.log10(e.header['EXPTIME'])-23.9))*(ST/px)**2); s=np.isnan(a[R<6]).sum()*1e6+np.isnan(a).sum()
                if best is None or s<best[0]: best=(s,a)
            D.append(dict(n=f'2021-08-05C{n%100}',zp=26.239,et=60.,a=best[1]))
    return D
def mof(a,x0,y0,h=9):
    i,j=int(round(y0/ST))+H,int(round(x0/ST))+H; v=a[i-h:i+h+1,j-h:j+h+1]; xx,yy=X[i-h:i+h+1,j-h:j+h+1],Y[i-h:i+h+1,j-h:j+h+1]
    if not np.isfinite(v).all(): return None
    m=lambda p:p[0]*(1+((xx-p[1])**2+(yy-p[2])**2)/p[3]**2)**-p[5]+p[4]; r=op.least_squares(lambda p:(m(p)-v).ravel(),[v.max()-np.median(v),x0,y0,1.,np.median(v),3.],bounds=([0,x0-2,y0-2,.2,-np.inf,1.5],[np.inf,x0+2,y0+2,5,np.inf,8])); p=r.x; fw=2*p[3]*np.sqrt(2**(1/p[5])-1); return p[1]-x0,p[2]-y0,fw,p[0]*np.pi*p[3]**2/(p[5]-1)/ST**2
D=load(band); ok=[]
for d in D:
    g=mof(d['a'],*MD); nn=np.isnan(d['a'][R<8]).sum()
    if g is None or nn: print(d['n'],'dropped: gap at',('shape star' if g is None else 'star'),nn); continue
    d.update(dx=g[0],dy=g[1],fw=g[2],Fm=g[3]); ok.append(d)
mx,my=np.median([d['dx'] for d in ok]),np.median([d['dy'] for d in ok])
fill=lambda a:np.where(np.isfinite(a),a,0.)
for d in ok:
    s=(-(d['dy']-my)/ST,-(d['dx']-mx)/ST); m=nd.shift(np.isfinite(d['a']).astype(float),s,order=1)>.98; d['a']=np.where(m,nd.shift(fill(d['a']),s,order=3),np.nan)
    print(d['n'],'zp',round(d['zp'],2),'fwhm',round(d['fw'],2),'M dwarf AB',round(23.9-2.5*np.log10(d['Fm']),3),'offset',round(d['dx']-mx,2),round(d['dy']-my,2))
S0=1.0/ST/2.355*0.9        # pre-smoothing of both images
def sm(a,s): m=np.isfinite(a); w=nd.gaussian_filter(m.astype(float),s); return np.where(w>.97,nd.gaussian_filter(fill(a),s)/np.maximum(w,.1),np.nan)
K=6; yy,xx=np.mgrid[-K:K+1,-K:K+1]; KO=[(i,j) for i,j in zip(yy.ravel(),xx.ravel()) if np.hypot(i,j)<=K]
def diff(tgt,ref):
    """target - kernel*ref in units of ref flux; kernel from 113 delta functions with a small smoothness prior; star region left out"""
    I=sm(tgt,S0); B=sm(ref,S0*0.6); C=[np.roll(np.roll(B,i,0),j,1) for i,j in KO]; edge=np.zeros_like(R,bool); edge[K+2:-K-2,K+2:-K-2]=True
    g=edge&(R>3.0)&(R<78)&np.isfinite(I)&np.all([np.isfinite(c) for c in C],0); hi=np.nanpercentile(B[g],99.7); g&=B<hi
    A=np.stack([c[g] for c in C]+[np.ones(g.sum()),X[g]/50,Y[g]/50,(X[g]/50)**2,(Y[g]/50)**2,X[g]*Y[g]/2500],1); y=I[g]; w=np.ones(len(y),bool); n=len(KO); L=np.zeros((A.shape[1],)*2); ix={k:t for t,k in enumerate(KO)}
    for k,t in ix.items():
        for dk in ((0,1),(1,0)):
            k2=(k[0]+dk[0],k[1]+dk[1])
            if k2 in ix: u=ix[k2]; L[t,t]+=1; L[u,u]+=1; L[t,u]-=1; L[u,t]-=1
    for _ in range(3):
        M=A[w].T@A[w]; lam=2e-4*np.trace(M[:n,:n])/n; s=np.linalg.solve(M+lam*L,A[w].T@y[w]); e=y-A@s; sd=1.48*np.median(np.abs(e[w])); w=np.abs(e)<4.5*sd
    mod=sum(a*c for a,c in zip(s[:n],C))+s[n]+s[n+1]*X/50+s[n+2]*Y/50+s[n+3]*(X/50)**2+s[n+4]*(Y/50)**2+s[n+5]*X*Y/2500; sc=s[:n].sum(); return (I-mod)/sc,I/sc,sc
def psf(I):
    h=11; i,j=(np.array([MD[1]+my,MD[0]+mx])/ST+H); i0,j0=int(round(i)),int(round(j)); v=I[i0-h-2:i0+h+3,j0-h-2:j0+h+3]; v=nd.shift(v,(i0-i,j0-j),order=3)[2:-2,2:-2]; b,a=np.mgrid[-h:h+1,-h:h+1]*ST; r=np.hypot(a,b); v=v-np.median(v[(r>2.4)&(r<2.86)]); v[r>2.4]=0; return v/v.sum(),r,v.sum()
rng=np.random.default_rng(11)
def spots(G,n=350):
    l=G[H,H]; P=[]
    while len(P)<n:
        x,y=rng.uniform(-70,70,2); i,j=int(y/ST)+H,int(x/ST)+H
        if np.hypot(x,y)>4 and .55*l<G[i,j]<1.8*l: P.append((i,j))
    return P
def flux(E,p,i,j):
    h=11; v=E[i-h:i+h+1,j-h:j+h+1]; t=RR<2.0; A=np.c_[p[t],np.ones(t.sum())]
    if not np.isfinite(v[t]).all(): return np.nan
    return np.linalg.lstsq(A,v[t],rcond=None)[0][0]
b,a=np.mgrid[-11:12,-11:12]*ST; RR=np.hypot(a,b)
def meas(tgt,ref,P): E,I,sc=diff(tgt,ref); p,_,fm=psf(I); f=flux(E,p,H,H); z=np.array([flux(E,p,i,j) for i,j in P]); return f,z,sc,fm,E,p
def plant(a,fw,F,beta=3.): g=fw/2/np.sqrt(2**(1/beta)-1); return a+F*(1+R**2/g**2)**-beta*(beta-1)/np.pi/(g/ST)**2
def stack(L):
    # reference: mean of frames after degrading to the worst seeing among them, first frame sets the scale
    F=max(d['fw'] for d in L); O=[]
    for d in L:
        a=sm(d['a'],max(np.sqrt(F**2-d['fw']**2)/2.355/ST,0.01)) if F-d['fw']>.02 else d['a']
        if O: g=np.isfinite(a)&np.isfinite(O[0])&(R>3)&(R<78); c=np.polyfit(a[g],O[0][g],1); a=a*c[0]+c[1]
        O.append(a)
    return np.where(np.mean([np.isfinite(o) for o in O],0)>.5,np.nanmean(O,0),np.nan)
SEL=[d for d in ok if d['fw']<1.45 and d['zp']>28.5 or d['n'].endswith(('C23','C24','C25','C26','C27'))]; g0=lambda a,b:[d for d in SEL if a<=d['n']<b]
def best(L,n): return sorted(L,key=lambda d:d['fw'])[:n]
faint=best(g0('2023','2024'),4); bright=best(g0('2014','2019'),5); print('faint reference',[(d['n'],round(d['fw'],2)) for d in faint]); print('bright reference',[(d['n'],round(d['fw'],2)) for d in bright])
RF,RB=stack(faint),stack(bright); P=spots(nd.gaussian_filter(fill(RF),30)); RES={}
np.save(f'ref_{band}.npy',np.array([RF,RB]))
for lab,ref in (('minus 2023',RF),('minus 2014-18',RB)):
    print('\n##',band,lab)
    for d in SEL:
        f,z,sc,fm,E,p=meas(d['a'],ref,P); m=np.nanmedian(z); e=max(1.48*np.nanmedian(np.abs(z-m)),np.nanpercentile(np.abs(z-m),68.3)); L={'r':4.75,'z':4.5,'i':4.3}.get(band,4.); f2=meas(plant(d['a'],d['fw'],L),ref,P[:1])[0]
        RES.setdefault(lab,[]).append((d['n'],f-m,e,z-m)); print(f"{d['n']} fwhm {d['fw']:.2f} scale {sc:.3f} flux {f-m:+.2f} +- {e:.2f} ({(f-m)/e:+.1f} s) rank {np.nanmean(z>=f):.3f}; planted {L} adds {f2-f:.2f}",flush=True)
    for l,a,b in (('2014-18','2014','2019'),('2021-08-05','2021','2022'),('2022-08-15','2022-08-10','2022-08-20'),('2022-08-29','2022-08-20','2022-09'),('2022-12-16','2022-12','2023'),('2023-02','2023-01','2023-03'),('2023-08+','2023-06','2024')):
        Q=[r for r in RES[lab] if a<=r[0]<b]
        if Q: w=np.array([1/r[2]**2 for r in Q]); w/=w.sum(); f=sum(k*r[1] for k,r in zip(w,Q)); z=sum(k*r[3] for k,r in zip(w,Q)); z=z[np.isfinite(z)]; e=max(1.48*np.median(np.abs(z)),np.percentile(np.abs(z),68.3)); print(f'  == {band} {lab} {l}: {f:+.2f} +- {e:.2f} uJy ({f/e:+.1f} s, {len(Q)} frames, rank {np.mean(z>=f):.3f})')
