"""Faint lights beside stars in speckle recordings (1,000 short pictures of 256 x 256 pixels each), from their mean power spectrum.
Two stars d pixels apart with brightness ratio f multiply the power spectrum of one star by 1 + f*f + 2 f cos(2 pi k.d/256): stripes. We flatten the spectrum, keep only fine structure, and look for stripes by a Fourier transform: a light at d gives two peaks at +d and -d (which of the two is right stays open)."""
import numpy as np
from numpy.fft import fft2,ifft2,fftshift,ifftshift
from scipy.ndimage import gaussian_filter,maximum_filter
N=256;Y,X=np.mgrid[-128:128,-128:128];R=np.hypot(X,Y);B=np.rint(R).astype(int)
def taper(n=256,p=.15):
    x=np.arange(n)+.5;m=int(n*p);w=np.ones(n);r=.5*(1-np.cos(np.pi*x[:m]/m));w[:m]=r;w[-m:]=r[::-1];return np.outer(w,w).astype('f')
W=taper()
def reduce(cube):
    "Mean power spectrum (zero frequency in the middle) and the sum of all pictures centered on their brightest smoothed spot."
    P=np.zeros((N,N));S=np.zeros((N,N));q=np.exp(-2*(np.pi*1.5/N)**2*ifftshift(R)**2).astype('f');xy=[]
    for a in range(0,len(cube),50):
        d=cube[a:a+50].astype('f');e=np.concatenate([d[:,:12].reshape(len(d),-1),d[:,-12:].reshape(len(d),-1)],1);d=(d-np.median(e,1)[:,None,None])*W;F=fft2(d);P+=(abs(F)**2).sum(0);s=ifft2(F*q).real
        for p,f in zip(s,d):i,j=np.unravel_index(p.argmax(),p.shape);S+=np.roll(f,(128-i,128-j),(0,1));xy.append((j,i))
    return fftshift(P)/len(cube),S/len(cube),np.array(xy)
def flat(P,lo=8,hi=84,fine=6.):
    "Fine structure of the spectrum in units of the star's own signal, and a weight = how much of the power is star and not noise."
    fl=np.median(P[(R>108)&(R<126)]);s=P-fl;pr=np.array([np.median(s[B==k]) if (B==k).any() else 0 for k in range(182)]);pr=np.maximum(pr,1e-9*pr.max());pr=np.exp(gaussian_filter(np.log(pr),1.));M=pr[B];y=np.clip(s/M,-2,4);w=(M/(M+fl))**2*np.clip((R-lo)/4,0,1)*np.clip((hi-R)/8,0,1);w[abs(X)<2]=0;w[abs(Y)<2]=0
    y=np.where(w>0,y,1.);g=lambda a:gaussian_filter(a,fine);sm=g(y*w)/np.maximum(g(w),1e-9);return (y/np.maximum(sm,.05)-1)*(w>0),w
def response(L):
    "Map of stripes from one or several spectra. A light of ratio f at d gives about 2f/(1+f*f)/2 at d and -d, times the loss by flattening (measured with planted lights)."
    y=0;w=0
    for P in L:a,b=flat(P);y=y+a*b;w=w+b
    y=y/np.maximum(w,1e-9);w=w/len(L);return fftshift(fft2(ifftshift(np.pad(y*w,128)))).real/w.sum()      # 512 x 512: half pixels
_y,_x=np.mgrid[-256:256,-256:256]/2.;_r=np.hypot(_x,_y)
def peaks(m,rmin=8.,rmax=40.):
    "Strongest peak in the upper half, not within 1.5 pixels of the camera's rows and columns through the star (its reading pattern lies there): x, y (pixels, refined), height, height in units of the scatter in its ring."
    ok=(_r>=rmin)&(_r<=rmax)&(abs(_x)>1.5)&(_y>1.5)&(m==maximum_filter(m,5));i,j=np.unravel_index(np.argmax(np.where(ok,m,-9)),m.shape);r=_r[i,j];ring=m[(abs(_r-r)<4)&(np.hypot(_x-_x[i,j],_y-_y[i,j])>4)&(np.hypot(_x+_x[i,j],_y+_y[i,j])>4)];sd=1.4826*np.median(abs(ring-np.median(ring)))
    c=m[i-1:i+2,j-1:j+2];dx=.25*(c[1,2]-c[1,0])/max(1e-12,2*c[1,1]-c[1,0]-c[1,2]);dy=.25*(c[2,1]-c[0,1])/max(1e-12,2*c[1,1]-c[0,1]-c[2,1]);return np.array([_x[i,j]+dx,_y[i,j]+dy,m[i,j],m[i,j]/sd])
def near(a,b,tol):return min(np.hypot(a[0]-b[0],a[1]-b[1]),np.hypot(a[0]+b[0],a[1]+b[1]))<=tol
def light(L,snr=6.,tol=1.5,part=2/3.):
    "The rule for a light: strongest peak of the sum stands out by snr, and in at least part of the recordings the strongest peak is the same."
    s=peaks(response(L));n=sum(near(peaks(response([P])),s,tol) for P in L);return dict(x=s[0],y=s[1],h=s[2],snr=s[3],same=n,of=len(L),yes=bool(s[3]>=snr and n>=np.ceil(part*len(L)-1e-9)))
def plant(P,x,y,mag):
    "The same spectrum with a second star: only the star's part gets stripes, not the noise."
    f=10**(-.4*mag);fl=np.median(P[(R>108)&(R<126)]);return fl+(P-fl)*(1+f*f+2*f*np.cos(2*np.pi*(X*x+Y*y)/N))/(1+f)**2
