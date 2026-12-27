# Measurement 2, ground-based images, step 2
"""Difference photometry at the target on the common 0.2 arcsec grid. Cross-convolution with the star profiles of both sides, linear fit for gain, offset, shift.
python -I diff.py <epoch globs, comma> <band> <out csv> <plant flux in AB25 units> <reference globs, comma> <gap days>"""
import sys,glob,os,warnings; warnings.filterwarnings('ignore')
import numpy as np
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter, shift as nshift
D,BAND,OUT=sys.argv[1:4]; FP=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
H=600; C=300   # work on a 601 px box = 120 arcsec
def ld(f):
    z=np.load(f); s=slice(H-C,H+C+1); n=os.path.basename(f); return dict(n=n,im=z['im'][s,s].astype('f4'),bad=z['bad'][s,s],T=z['T'],nz=float(z['nz']),fw=float(z['fwhm']),band=str(z['band']),date=str(z['date'])[:19],zerr=float(z['zerr']))
def lst(g): return sorted({f for p in g.split(',') for f in glob.glob(p)})
def good(a): return a['band']==BAND and np.isfinite(a['nz']) and np.isfinite(a['T']).all() and a['T'].max()>0 and a['nz']<20 and not a['bad'][C-8:C+9,C-8:C+9].any()
fr=[a for a in (ld(f) for f in lst(D)) if good(a)]; allref=[a for a in (ld(f) for f in lst(sys.argv[5])) if good(a)]; GAP=float(sys.argv[6])
def coadd(L):
    w=np.array([1/(a['nz']*a['fw'])**2 for a in L]); w/=w.sum(); g=[]
    r0=L[int(np.argmax(w))]; bad=np.any([a['bad'] for a in L],0); return dict(im=sum(x*a['im'] for x,a in zip(w,L)),T=sum(x*a['T'] for x,a in zip(w,L)),bad=bad,n=len(L),date='/'.join(sorted({a['date'][:10] for a in L})))
yy,xx=np.mgrid[-C:C+1,-C:C+1]; rr=np.hypot(xx,yy)
def sub(N,R,ctl=None,plant=0):
    n=N['im'].copy()
    if plant:
        h=N['T'].shape[0]//2
        for (x,y) in ctl:
            ix,iy=int(round(x)),int(round(y)); n[iy-h:iy+h+1,ix-h:ix+h+1]+=plant*N['T']
    a=fftconvolve(n,R['T'],mode='same'); b=fftconvolve(R['im'],N['T'],mode='same'); bd=gaussian_filter((N['bad']|R['bad']).astype(float),3)>1e-3
    gx=np.gradient(b,axis=1); gy=np.gradient(b,axis=0); lap=gaussian_filter(b,3)-b
    m=(rr<225)&(rr>10)&~bd&(b<np.nanpercentile(b[rr<225],99.7)); M=np.c_[b[m],gx[m],gy[m],lap[m],np.ones(m.sum())]; yv=a[m]
    for _ in range(4): c=np.linalg.lstsq(M,yv,rcond=None)[0]; r=yv-M@c; k=np.abs(r)<4*1.4826*np.median(np.abs(r)); M,yv=M[k],yv[k]
    d=a-(c[0]*b+c[1]*gx+c[2]*gy+c[3]*lap+c[4]); K=fftconvolve(N['T'],R['T'],mode='same'); K=K/K.sum()*N['T'].sum()*R['T'].sum(); return d,K,c,bd
def meas(d,K,x,y):
    h=12; ix,iy=int(round(x)),int(round(y)); s=d[iy-h:iy+h+1,ix-h:ix+h+1]; c=K.shape[0]//2; k=K[c-h:c+h+1,c-h:c+h+1]; M=np.c_[k.ravel(),np.ones(k.size)]; return np.linalg.lstsq(M,s.ravel(),rcond=None)[0][0]
gal=gaussian_filter(coadd(allref)['im'],8); g0=gal[C,C]
rng=np.random.default_rng(1); 
def controls(ref,bd,n=300):
    im=ref['im']; loc=gaussian_filter(np.abs(im-gaussian_filter(im,8)),2); ok=(np.abs(gal/g0-1)<.35)&(rr>18)&(rr<240)&~bd&(loc<np.quantile(loc[(np.abs(gal/g0-1)<.35)&(rr<240)],.8)); Y,X=np.nonzero(ok); p=[]; 
    for j in rng.permutation(len(Y)):
        if all((X[j]-a)**2+(Y[j]-b)**2>14**2 for a,b in p): p.append((X[j],Y[j]))
        if len(p)>=n: break
    return p
def runs(L,gap=40):
    from datetime import datetime as dt
    L=sorted(L,key=lambda a:a['date']); o=[]; 
    for a in L:
        t=dt.fromisoformat(a['date'][:19]); 
        if o and (t-o[-1][1]).days<gap: o[-1][0].append(a); o[-1][1]=t
        else: o.append([[a],t])
    return [q[0] for q in o]
res=[]
print(BAND,'galaxy level at target %.2f per px (AB25), frames'%g0,len(fr))
for g in runs(fr,GAP):
    N=coadd(g); ref=[a for a in allref if a['n'] not in {q['n'] for q in g}]; R=coadd(ref); d,K,c,bd=sub(N,R); f=meas(d,K,C,C); p=controls(R,bd); b=np.array([meas(d,K,x,y) for x,y in p]); med=np.median(b); s=1.4826*np.median(np.abs(b-med))
    d2,K2,_,_=sub(N,R,p[::2],FP); pl=np.array([meas(d2,K2,x,y) for x,y in p[::2]]); near=np.array([(x-C)**2+(y-C)**2<120**2 for x,y in p])
    sn=b.std(); print(N['date'][:34].ljust(34),'n',N['n'],'gain %.3f shift %.2f %.2f'%(c[0],c[1],c[2]),'dF %.3f +- %.3f (std %.3f, n %d) S/N %.1f'%(f-med,s,sn,len(b),(f-med)/s),'planted %.2f back %.3f +- %.3f, found>3s %.0f%%'%(FP,np.median(pl)-med,1.4826*np.median(np.abs(pl-np.median(pl))),100*np.mean(pl-med>3*s)),flush=True)
    res.append((BAND,N['date'],N['n'],f-med,s,sn,len(b),np.median(pl)-med,np.mean(pl-med>3*s)))
    np.savez_compressed(f"{os.path.dirname(OUT)}/{os.path.basename(OUT)[:-4]}_{N['date'][:10]}.npz",d=d[C-60:C+61,C-60:C+61],K=K,n=N['im'][C-60:C+61,C-60:C+61],r=R['im'][C-60:C+61,C-60:C+61])
open(OUT,'w').write('band,dates,n,dF_AB25,err,std,ncontrol,planted_back,planted_found\n'+'\n'.join(','.join(str(v) for v in r) for r in res)+'\n')
