"""Light lost in the dip in electrons, against the star's own brightness (Gaia red magnitude): a depth that neighbours cannot dilute"""
import numpy as np,glob
from astropy.io import fits
from astropy.wcs import WCS
from bary import shift
R=[]
for n,ra,de,P,T0,rp,dep in(('55093314',161.650137,-11.159125,6.758549,3726.7374,13.8315,26.3),('339908175',279.92551,-47.236126,6.174752,3227.0604,13.8763,17.7),('405406938',329.100954,1.411139,4.095993,3538.6377,13.8947,13.1)):
    f=fits.open(glob.glob(f'tc/{n}/*.fits')[0]);h=f[1].data;b,k=shift(f,ra,de);t=np.array(h['TIME'],float)+b;F=np.array(h['FLUX'],float);g=k&(h['QUALITY']==0)&np.isfinite(F).all((1,2));t,F=t[g],F[g];x,y=WCS(f[2].header).all_world2pix(ra,de,0);yy,xx=np.indices(F.shape[1:]);r=np.hypot(xx-x,yy-y)
    c=np.round((t-T0)/P);hr=(t-T0-c*P)*24;L=[];J=[]
    for q in(1.6,2.1):
        a=np.clip(q+.5-r,0,1);bg=r>q+1;s=(F*a).sum((1,2))-np.median(F[:,bg],1)*a.sum();l=[]
        for e in np.unique(c):
            i=(c==e)&(abs(hr)<.95);o=(c==e)&(abs(hr)>1.7)&(abs(hr)<4.5)
            if i.sum()<25 or (o&(hr<0)).sum()<25 or (o&(hr>0)).sum()<25:continue
            l.append(np.polyval(np.polyfit(hr[o],s[o],1),0)-np.mean(s[i]))
        L.append((np.mean(l),np.std(l,ddof=1)/len(l)**.5));J.append(np.median(s))
    full=10**(-.4*(rp-20.44));print('TIC',n,'dips',len(l),'expected light %.0f e/s'%full,*['| radius %.1f px: light in aperture %.0f, lost %.2f +- %.2f = %.1f +- %.1f ppt of the expected light'%(q,j,*l,l[0]/full*1000,l[1]/full*1000) for q,l,j in zip((1.6,2.1),L,J)],'| entry',dep)
