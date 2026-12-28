"""Second eclipse of Gaia DR4 4310876271511486208 in WISE: brightness and place of the light, visit by visit"""
import numpy as np,json
from astropy.io import ascii
t=ascii.read('wise.tbl',format='ipac');F=lambda k:np.ma.filled(np.ma.asarray(t[k],float),np.nan);T,m1,m2,de=F('mjd'),F('w1mpro'),F('w2mpro'),(F('dec')-9.660058)*3600
v=[];k=np.round(T/8);ecl=(abs(T-58745.1)<5)|(abs(T-60040.6)<5);o1,o2,od=[np.nanmedian(x[~ecl]) for x in(m1,m2,de)]
sh=10**(-.4*12.646)/(10**(-.4*12.646)+10**(-.4*12.874));print('share of the target in the WISE light, from 2MASS K: %.3f'%sh);med=lambda x:(np.nanmedian(x),1.25*1.48*np.nanmedian(abs(x-np.nanmedian(x)))/np.isfinite(x).sum()**.5)
for g in np.unique(k):
    q=k==g
    if q.sum()<8:continue
    a,b,c=med(m1[q]-o1),med(m2[q]-o2),med(de[q]);P=1293.;ph=((T[q].mean()-59096.5)/P+.5)%1-.5
    v.append((T[q].mean(),*a,*b,*c,bool(ecl[q].any())));print('%.1f n%2d W1 %+.3f +- %.3f W2 %+.3f +- %.3f north %+.2f +- %.2f arcsec, days from main %+.0f %s'%(T[q].mean(),q.sum(),*a,*b,*c,ph*P,'<- second eclipse' if ecl[q].any() else ''))
A=np.array([x[1:] for x in v],float);e=A[:,-1]>0;n=A[~e]
mean=(A[:,0]+A[:,2])/2;print('mean of W1 and W2: normal visits scatter %.3f, largest %.3f (%d visits); in eclipse'%(mean[~e].std(),mean[~e].max(),(~e).sum()),mean[e].round(3))
print('place: normal %.2f, scatter %.2f, lowest %.2f; in eclipse'%(n[:,4].mean(),n[:,4].std(),n[:,4].min()),A[e,4].round(2))
for x in A[e]:
    for nm,m in(('W1',x[0]),('W2',x[2])):l=(1-10**(-.4*m))/sh;print(nm,'fade of the target alone %.2f mag'%(-2.5*np.log10(1-l)),end='; ')
    L=1-10**(-.4*(x[0]+x[2])/2);print('expected place shift %.2f arcsec, seen %.2f'%(-4.6*((1-sh)/(1-L)-(1-sh)),x[4]-n[:,4].mean()))
json.dump([[round(x[0],1),round((x[1]+x[3])/2,3)] for x in v],open('plot.json','w'))
