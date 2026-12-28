import glob,re,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from bary import shift
RA,DE=342.980006,46.546649;P,T0=45.0943,2833.533
def load(s,rad):
    f=fits.open(glob.glob(f'tcb/s{s}/*.fits')[0]);h=f[1].data;x,y=WCS(f[2].header).all_world2pix(RA,DE,0);t=np.array(h['TIME'],float)+shift(f,RA,DE)[0];F=np.array(h['FLUX'],float);g=(h['QUALITY']==0)&np.isfinite(t)&np.isfinite(F).all((1,2));t,F=t[g],F[g];yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y);m=np.median(F,0);k=(r>3)&(m<np.percentile(m[r>3],40));return t,((F-np.median(F[:,k],1)[:,None,None])*np.clip(rad+.5-r,0,1)).sum((1,2))
if __name__=='__main__':
    for s in(16,17,56,57,76,77,83,84):
        t,l=load(s,2.);l/=np.median(l);n=np.arange(np.ceil((t[0]-T0)/P-.02),(t[-1]-T0)/P+.02);print('S%d %.2f..%.2f %d pts exp %.1f min noise %.4f phase %.3f..%.3f'%(s,t[0],t[-1],len(t),np.median(np.diff(t))*1440,1.48*np.median(abs(np.diff(l)))/2**.5,((t[0]-T0)/P)%1,((t[-1]-T0)/P)%1),'expected eclipses',[(int(a),round(T0+a*P,2),int((abs(t-T0-a*P)<.09).sum())) for a in n])
        for a in n:
            k=abs(t-T0-a*P)<.12
            if k.sum():print('   ',[(round((u-T0-a*P)*24,2),round(v,3)) for u,v in zip(t[k][::3],l[k][::3])])
