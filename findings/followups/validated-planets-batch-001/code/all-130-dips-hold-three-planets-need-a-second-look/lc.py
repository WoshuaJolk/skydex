# QLP light curves: quality cut, 30-minute bins, running median, all sectors of one star
import glob,csv,numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter
def star(tic,dur=.12,win=None,flux='SAP_FLUX'):
    T,F,E,S=[],[],[],[]; win=win or max(1.0,4*dur)
    for f in sorted(glob.glob('lc/*%016d_*'%int(tic))):
        h=fits.open(f); d=h[1].data; t=d['TIME'].astype(float)+2457000; y=d[flux].astype(float); q=(d['QUALITY']&~(1<<12|1<<14))==0; k=q&np.isfinite(t)&np.isfinite(y)&(y>0); t,y=t[k],y[k]
        if len(t)<200: continue
        b=np.floor(t*48).astype(int); u,i=np.unique(b,return_inverse=True); n=np.bincount(i); tb=np.bincount(i,t)/n; o=np.argsort(i,kind='stable'); yb=np.array([np.median(z) for z in np.split(y[o],np.cumsum(n)[:-1])]); g=n>=max(1,.5*np.median(n)); tb,yb=tb[g],yb[g]
        seg=np.r_[0,np.cumsum(np.diff(tb)>.4)]
        for s in range(seg.max()+1):
            m=seg==s
            if m.sum()<40: continue
            a,c=tb[m],yb[m]; w=int(win*48)|1; tr=median_filter(c,w,mode='nearest'); r=c/tr-1; tr=tr*(1+median_filter(np.where(abs(r)<4*1.4826*np.median(abs(r)),r,0),w,mode='nearest')); r=c/tr-1; e=1.4826*np.median(abs(r-np.median(r)))
            ok=(r<4.5*e)&(r>-.03); ok[:6]=False; ok[-6:]=False; T+=list(a[ok]); F+=list(r[ok]*1e6); E+=list(np.full(ok.sum(),e*1e6)); S+=[int(f.split('_s')[1][:4])]*ok.sum()
    o=np.argsort(T); return [np.array(x)[o] for x in(T,F,E,S)]
def depth(t,y,w,P,t0,dur):
    x=(t-t0+P/2)%P-P/2; m=abs(x)<dur/2*.9; return ((y*w)[m].sum()/w[m].sum(),w[m].sum()**-.5,m) if m.any() else (0,np.inf,m)
def scan(t,y,w,P,dur,n=None):
    # depth at every phase of one period: returns phases, depth, formal error
    st=dur/4; nb=int(np.ceil(P/st)); p=((t/P)%1*nb).astype(int)%nb; a=np.bincount(p,y*w,nb); b=np.bincount(p,w,nb); k=np.ones(4); r=lambda z:np.convolve(np.r_[z,z[:3]],k,'valid'); A,B=r(a),r(b); B=np.where(B>0,B,np.nan); return (np.arange(nb)+2)/nb*P,-A/B,B**-.5
