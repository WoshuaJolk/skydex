"""Independent photometry B: star field from the SAME absolute pixels within +/-1.5 d (local in time,
asteroid >5 px away), then a Gaussian PSF + constant fit at the predicted position. Written separately
from s3phot.py (which uses a whole-sector median and an aperture)."""
import numpy as np,sys,json,collections
fn,out=sys.argv[1],sys.argv[2]
z=np.load(fn); raw=(z['stamp']+z['stpl']).astype(np.float64); X=z['ax']; Y=z['ay']; t=z['t']; SH=raw.shape[1]//2
ok=np.isfinite(raw).all((1,2))&np.isfinite(X)&np.isfinite(t)
idx=np.where(ok)[0]
pix=collections.defaultdict(list)
for i in idx:
    x0=int(round(X[i])); y0=int(round(Y[i]))
    for dy in range(-SH,SH+1):
        for dx in range(-SH,SH+1):
            pix[(y0+dy,x0+dx)].append(i)
P={k:np.array(v) for k,v in pix.items()}
H=3; yy,xx=np.mgrid[-H:H+1,-H:H+1]
A=np.full(len(t),np.nan); C=np.full(len(t),np.nan); NREF=np.zeros(len(t))
s=0.8
for i in idx:
    x0=int(round(X[i])); y0=int(round(Y[i])); dxs=X[i]-x0; dys=Y[i]-y0
    d=np.full((2*H+1,2*H+1),np.nan); nref=[]
    for dy in range(-H,H+1):
        for dx in range(-H,H+1):
            js=P[(y0+dy,x0+dx)]
            js=js[(np.abs(t[js]-t[i])<1.5)]
            dist=np.hypot(X[js]-(x0+dx),Y[js]-(y0+dy))
            js=js[dist>5]
            if len(js)<10: continue
            vals=raw[js,dy-(np.round(Y[js]).astype(int)-y0)+SH,dx-(np.round(X[js]).astype(int)-x0)+SH]
            d[dy+H,dx+H]=raw[i,dy+SH,dx+SH]-np.median(vals); nref.append(len(js))
    if np.isnan(d).sum()>5: continue
    m=np.isfinite(d).ravel()
    g=np.exp(-((xx-dxs)**2+(yy-dys)**2)/(2*s*s)).ravel(); g/=g.sum()
    D=np.vstack([g,np.ones(g.size)]).T[m]; dd=d.ravel()[m]
    c,*_=np.linalg.lstsq(D,dd,rcond=None); r=dd-D@c
    A[i]=c[0]; C[i]=np.sum(r*r)/m.sum(); NREF[i]=np.median(nref)
c0=np.nanmedian(C); keep=np.isfinite(A)&(C<4*c0)&(A>0)
print(json.dumps({'frames':int(ok.sum()),'fitted':int(np.isfinite(A).sum()),'kept':int(keep.sum())}))
np.savez(out,t=t,A=np.where(keep,A,np.nan),chi2=C)
