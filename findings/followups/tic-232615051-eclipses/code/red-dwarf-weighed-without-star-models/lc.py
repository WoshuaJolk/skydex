"""TIC 232615051: light around each predicted eclipse, times corrected for the star, straight or curved baseline outside the eclipse"""
import glob,sys,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from bary import shift
RA,DE=259.265497,60.440639;P,TM,TS=243.32314,2600.1195,1739.3829
EV=[(16,2,0),(47,1,0),(51,2,4),(56,1,1),(60,2,5),(74,1,3),(78,2,7),(83,1,4)]
def load(s,rad):
    f=fits.open(glob.glob(f'tcm/s{s}/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(RA,DE,0);t=np.array(h['TIME'],float)+shift(f,RA,DE)[0];F=np.array(h['FLUX'],float);g=(h['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2));t,F=t[g],F[g];yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);m=np.median(F,0);k=(r>3.5)&(m<np.percentile(m[r>3.5],35));return t,((F-np.median(F[:,k],1)[:,None,None])*np.clip(rad+.5-r,0,1)).sum((1,2)),(x,y)
def cut(s,w,n,rad,span=20.,deg=1):
    t,l,_=load(s,rad);d=(t-(TM if w==1 else TS)-n*P)*24;k=abs(d)<span;d,v=d[k],l[k];o=abs(d)>(4.9 if w==1 else 6.);p=np.polyfit(d[o],v[o],deg);v=v/np.polyval(p,d);return d,v,1.48*np.median(abs(v[o]-np.median(v[o]))),np.median(np.diff(d))
if __name__=='__main__':
    for s,w,n in EV:
        for rad in(1.6,2.6):
            d,v,e,x=cut(s,w,n,rad);b=np.round(d/1.);print('S%d'%s,'main' if w==1 else 'second',n,'ap',rad,'before %d after %d noise %.4f exp %.0f min'%((d<-5).sum(),(d>5).sum(),e,x*60),' '.join('%.3f'%((v[b==i].mean()-1)*100) for i in range(-9,10) if (b==i).any()))
