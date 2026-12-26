"""third_measurement.py EXPOSURE spec-target.fits spec-star.fits [spec-star2.fits] : the third, plainest measurement of the asteroid light, for one spectrum, from the full SDSS files (with single exposures) of the target and of the standard stars named in third_measurement.csv.
Electrons (flux/calib) of the target over those of the stars, each star divided by its own published spectrum; 24 pieces per band, clipped mean. signal = excess of the predicted exposure over the median of the others, in sigma, both bands together.
Files: data.sdss.org/sas/dr17, folders eboss/spectro/redux/v5_13_2/spectra/full/PLATE/ or sdss/spectro/redux/26 (or 103, 104)/spectra/full/PLATE/.  uv run --with numpy,astropy python third_measurement.py 149387 spec-3647-56219-0802.fits spec-3647-56219-0816.fits spec-3647-56219-0844.fits"""
import sys,numpy as np
from astropy.io import fits
BAND={'b':(4300,5500),'r':(6400,7500)}; NB=24
SCATTER={'BOSS/eBOSS':(.025,.031),'SDSS-I/II':(.019,.015)}   # usual change from exposure to exposure, blue and red, measured on bright targets without an asteroid
def load(f):
    h=fits.open(f,memmap=False); c=h[1].data; o={}
    for x in h[4:]:
        n=x.header.get('CAMERAS','').strip()
        if not n: continue
        d=x.data[np.argsort(x.data['loglam'])]; cal=d['calib'].astype(float); iv=d['ivar'].astype(float)
        with np.errstate(all='ignore'): e=d['flux']/cal; v=np.where(iv>0,1/(iv*cal**2),np.nan)
        bad=~np.isfinite(e)|~np.isfinite(v)|(cal<=0); e[bad]=np.nan; v[bad]=np.nan; o[(n[0],int(x.header['EXPOSURE']))]=(10**d['loglam'].astype(float),e,v)
    return (10**c['loglam'].astype(float),c['flux'].astype(float)),o
def pieces(w,y,b,fn):
    i=np.digitize(w,np.linspace(*BAND[b],NB+1))-1; r=np.full(NB,np.nan)
    for j in range(NB):
        q=y[i==j]; q=q[np.isfinite(q)]
        if len(q)>8: r[j]=fn(q)
    return r
def level(t,stars,b,ex):
    th=[]
    for (w0,f0),o in stars:
        if (b,ex) in o: w,e,_=o[(b,ex)]; r=np.interp(w,w0,f0); r[r<=0]=np.nan; th.append(pieces(w,e/r,b,np.nanmedian))
    if not th or (b,ex) not in t[1]: return None
    th=np.nanmean(th,0); w,e,v=t[1][(b,ex)]; y=pieces(w,e,b,np.mean)/th; n=pieces(w,v,b,lambda q:np.mean(q)/len(q))/th**2; ok=np.isfinite(y*n)
    if ok.sum()<12: return None
    m=np.median(y[ok]); s=1.4826*np.median(abs(y[ok]-m)); g=ok&(abs(y-m)<=5*max(s,1e-9)+5*np.sqrt(np.where(ok,n,0))); return y[g].mean(),n[g].sum()/g.sum()**2
def signal(L,j,frac):
    """L: (exposure, blue, its variance, red, its variance) for every exposure; j: index of the predicted one"""
    a=np.array([x[1:] for x in L]); n=np.arange(len(a))!=j; S=[]
    for b in (0,1): y,v=a[:,2*b],a[:,2*b+1]; m=np.median(y[n]); S.append((y[j]-m)/np.sqrt(v[j]+v[n].mean()/n.sum()*1.3+(frac[b]*m)**2))
    s=sum(S)/2**.5; return s,bool(s>4 and min(S)>1 and (a[:,0]+a[:,2]).argmax()==j),bool(a[:,0].argmax()==j and a[:,2].argmax()==j)
if __name__=='__main__':
    ex=int(sys.argv[1]); t=load(sys.argv[2]); st=[load(f) for f in sys.argv[3:]]; L=[]
    for x in sorted({k[1] for k in t[1]}):
        b,r=level(t,st,'b',x),level(t,st,'r',x)
        if b and r: L.append((x,*b,*r)); print('exposure',x,'blue %.3f red %.3f (1e-17 erg/s/cm2/A)'%(b[0],r[0]),'<- predicted' if x==ex else '')
    s=signal(L,[x[0] for x in L].index(ex),SCATTER['BOSS/eBOSS' if max(w[0].max() for w in t[1].values())>9500 else 'SDSS-I/II']); print('signal %.1f, detected %s, brightest in both bands %s'%s)
