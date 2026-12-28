"""Where does the light disappear in eclipse? The image of the lost light is compared with the image of both stars together.
D = a*I + bx*dI/dx + by*dI/dy : the lost light sits (-bx/a, -by/a) pixels away from the common centre; used by odds.py and var.py"""
import numpy as np,warnings,json,sys;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
from scipy.interpolate import RectBivariateSpline as RS
P,T0=4.8072816,2461269.2468-2457000;yr=9.5
A=np.array([51.085347,-26.988691]);B=np.array([51.085634,-26.988546]);cd=np.cos(np.radians(A[1]))
sep=(B-A)*[cd,1]*3600;L=np.hypot(*sep);uv=sep/L;f=10**(-.4*(12.3716-10.7295));fB=f/(1+f);print('B from A: %.3f arcsec, share of light in G %.3f; common centre to A %.3f, to B +%.3f arcsec along the line'%(L,fB,-fB*L,(1-fB)*L))
def sector(k):
    h=fits.open(f'{k}_tp.fits');d=h[1].data;ok=((d['QUALITY']&~(128+4096+32768))==0)&np.isfinite(d['TIME'])&np.isfinite(d['FLUX']).all((1,2))&np.isfinite(d['POS_CORR1'])&np.isfinite(d['POS_CORR2']);t=d['TIME'][ok].astype(float);F=d['FLUX'][ok].astype(float);pc=np.c_[d['POS_CORR1'][ok],d['POS_CORR2'][ok]].astype(float)
    w=WCS(h[2].header);x,y=w.all_world2pix(*A,0);o=w.all_pix2world([[x,y],[x+1,y],[x,y+1]],0);J=np.array([(o[1]-o[0])*[cd,1],(o[2]-o[0])*[cd,1]]).T*3600   # arcsec (east, north) per pixel
    return t,F,pc,float(x),float(y),J
def event(t,F,tc,pc=None,hi=1.05,a=2.0,b=8.0):   # mean image lost in one eclipse
    h=(t-tc)*24;i=abs(h)<hi;o=(abs(h)>a)&(abs(h)<b)
    if i.sum()<45 or (h[o]<0).sum()<60 or (h[o]>0).sum()<60:return None
    w=abs(h)<b;h,F,i,o=h[w],F[w],i[w],o[w];X=np.c_[np.ones(len(h)),h,h*h,h**3];X=X if pc is None else np.c_[X,pc[w]-pc[w][o].mean(0)];c=np.linalg.lstsq(X[o],F[o].reshape(o.sum(),-1),rcond=None)[0];q=(X[o]@c-F[o].reshape(o.sum(),-1));return ((X[i]@c-F[i].reshape(i.sum(),-1)).mean(0)).reshape(11,11),c[0].reshape(11,11)
def deriv(I):
    g=np.arange(11.);s=RS(g,g,I,kx=3,ky=3,s=0);return s(g,g,dy=1),s(g,g,dx=1)   # d/dcolumn, d/drow
def shift(D,I,x,y,dv,r=2.6):
    yy,xx=np.mgrid[:11,:11];m=np.hypot(xx-x,yy-y)<r;M=np.c_[I[m],dv[0][m],dv[1][m]];c=np.linalg.lstsq(M,D[m],rcond=None)[0];return c
