"""Every dip of TIC 432012467 measured again: own light curves, local straight line, three apertures. usage: dip.py"""
import glob,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
P,T0,RA,DE=.434618,2241.6370,129.36487,4.976457
EX={7:30,34:10,61:200/60,88:200/60}
def cube(s,ra=RA,de=DE):
    f=fits.open(glob.glob(f'tc/s{s}/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(ra,de,0);t=np.array(h['TIME'],float);F=np.array(h['FLUX'],float);q=np.array(h['QUALITY'])
    g=(q==0)&np.isfinite(t)&np.isfinite(F).all((1,2));return t[g],F[g],float(x),float(y)
def light(s,rad=1.6,ra=RA,de=DE):
    t,F,x,y=cube(s,ra,de);yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);m=np.median(F,0);k=(r>3)&(m<np.percentile(m[r>3],30));b=np.median(F[:,k],1);w=np.clip(rad+.5-r,0,1);f=((F-b[:,None,None])*w).sum((1,2));g=abs(b-np.median(b))<6*1.48*np.median(abs(b-np.median(b)))+30
    if EX[s]<9:
        u,i,n=np.unique(np.floor(t[g]*144),return_inverse=True,return_counts=True);e=n>=2;return (np.bincount(i,t[g])/n)[e],(np.bincount(i,f[g])/n)[e]/np.median(f[g]),b[g][:1]
    return t[g],f[g]/np.median(f[g]),b[g]
def box(h,ex):   # 0.8 h dip, exposure smoothing
    return np.clip((.8/2+.075-abs(h[:,None]+np.linspace(-.5,.5,9)*ex/60))/.15,0,1).mean(1)
def meas(t,f,ex,off=0.,win=2.6,deg=1):
    n0,n1=int(np.ceil((t[0]-T0-off)/P)),int((t[-1]-T0-off)/P);o=[]
    for n in range(n0,n1+1):
        h=(t-T0-off-n*P)*24;k=abs(h)<win
        if k.sum()<.8*2*win*60/ex or (abs(h)<.4).sum()<.6*.8*60/ex:continue
        A=np.c_[np.vander(h[k]/win,deg+1),-box(h[k],ex)];c=np.linalg.lstsq(A,f[k],rcond=None)[0];o.append((n,c[-1]*100,T0+off+n*P))
    return np.array(o)
OFF=np.arange(2.8,7.7,.25)/24
if __name__=='__main__':
    for nm,ra,de in(('target',RA,DE),):
        for rad in(1.0,1.6,2.5):
            for s in EX:
                t,f,b=light(s,rad,ra,de);ex=max(EX[s],10)
                for deg in(1,2):
                    d=meas(t,f,ex,deg=deg);C=[meas(t,f,ex,o,deg=deg)[:,1] for o in OFF];cs=np.array([c.std(ddof=1) for c in C]);cm=np.array([c.mean() for c in C])
                    print(nm,'r%.1f'%rad,'deg',deg,'S%-2d n %2d mean %+.3f +- %.3f | dip scatter %.3f, off-dip %.3f (max %.3f) | deepest %.2f'%(s,len(d),d[:,1].mean(),cm.std(ddof=1),d[:,1].std(ddof=1),np.median(cs),cs.max(),d[:,1].max()))
    t,f,b=light(34);d=meas(t,f,10);print(' '.join('%d:%.2f'%(a,b) for a,b,_ in d))
