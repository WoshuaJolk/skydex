"""bin.py: fit the calibrated power spectra of HR 9107 with a two-star fringe. PS_target/PS_calibrator = S(|u|)*[1+r^2+2r cos(2pi u.s)], S = smooth radial/low-order term. Pixel frame first.
Also the directed map: Re/Im of CS_target/CS_calibrator -> +s has weight r, -s has about r^2."""
import sys,numpy as np
from scipy.ndimage import gaussian_filter
D='spk/'
n=256; f=np.fft.fftfreq(n); FX,FY=np.meshgrid(f,f); R=np.hypot(FX,FY)
def load(names,kind='PS'):
    out=0
    for a in names: out=out+np.load(D+a+'.npz')[kind].mean(0)
    return out/len(names)
def fc(px=.0096,lam=832e-9,Dm=8.1): return Dm/lam/206264.806*px     # cut-off in cycles per pixel
def clean(P,cut): hi=(R>cut*1.08)&(R<.5); return P-np.median(P[hi]) if hi.sum()>500 else P-P[(R>.49)].mean()
def basis(m,cut,order=6):          # smooth nuisance: low-order even polynomials in u,v
    x,y=FX[m]/cut,FY[m]/cut; return np.column_stack([x**i*y**j for i in range(order+1) for j in range(order+1-i) if (i+j)%2==0])
def scan(T,Cc,cut,lo=.12,hi=.85,order=6,grid=np.arange(-20,20.01,.5)):
    m=(R>lo*cut)&(R<hi*cut)&(FX>=0); q=(T/Cc)[m]; q=q/np.median(q); w=1/np.maximum(gaussian_filter(np.abs(T/Cc/np.median((T/Cc)[m])-gaussian_filter(T/Cc/np.median((T/Cc)[m]),2)),6)[m],1e-3)
    w=np.minimum(w,np.percentile(w,90)); B=basis(m,cut,order)*w[:,None]; Q,_=np.linalg.qr(B); y=q*w; y=y-Q@(Q.T@y); x_,y_=FX[m],FY[m]; lvl=(B@np.linalg.lstsq(B,q*w,rcond=None)[0]); A=np.zeros((len(grid),len(grid)))
    for i,sy in enumerate(grid):
        c=np.cos(2*np.pi*(x_[:,None]*grid[None,:]+y_[:,None]*sy))*lvl[:,None]; c=c-Q@(Q.T@c); nn=(c*c).sum(0); A[i]=np.where(nn>1e-9*len(y),(c.T@y)/np.maximum(nn,1e-30),0)
    return grid,A/2,m      # A/2 = r in the small-r limit
