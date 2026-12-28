"""H-alpha against r on the same night (June 2018): total light in 1.5 arcsec circles, star against field stars"""
import numpy as np,glob
from astropy.io import fits
from astropy.wcs import WCS
from two import RA,DE,G,PR,PD,i0
def ap(f):
    h=fits.open(f);d=h[1].data.astype(float);w=WCS(h[1].header);px,py=w.all_world2pix(RA,DE,0);yy,xx=np.mgrid[:d.shape[0],:d.shape[1]];o=[]
    for x,y in zip(px,py):
        r=np.hypot(xx-x,yy-y)
        if not(20<x<d.shape[1]-20 and 20<y<d.shape[0]-20):o.append(np.nan);continue
        s=np.median(d[(r>14)&(r<26)]);k=r<7;o.append((d[k]-s).sum())
    return np.array(o)
n=np.mean([ap('vst/14_47_18_741.fits')],0);r=ap('vst/14_47_18_758.fits');i=ap('vst/14_47_18_771.fits')
sep=np.hypot((RA[:,None]-RA)*3600,(DE[:,None]-DE)*3600);iso=np.array([not any((sep[j]<4)&(sep[j]>0)&(G<G[j]+2.5)) for j in range(len(G))])
q=-2.5*np.log10(n/r);c=-2.5*np.log10(r/i);k=np.isfinite(q)&(G<18)&iso&(np.arange(len(G))!=i0);z=np.median(q[k]);sl=np.polyfit(c[k],q[k],1);res=q-np.polyval(sl,c);print('field stars',k.sum(),'scatter of H-alpha minus r: %.3f mag'%(1.48*np.median(abs(q[k]-z))),'after colour term %.3f'%np.std(res[k]));print('our star: %.3f mag against the middle of the field, %.3f after colour term (minus = extra H-alpha); r-i against field %.2f'%(q[i0]-z,res[i0],c[i0]-np.median(c[k])));ew=lambda dm:107*(10**(-.4*dm)-1);print('means extra H-alpha width of about %.0f A (filter about 107 A wide)'%ew(res[i0]))
f=np.isfinite(res)&iso&(np.arange(len(G))!=i0)
for lo,hi in((15,17),(17,18),(18,19)):s=f&(G>lo)&(G<hi);print('field G %d-%d: n %d scatter %.3f'%(lo,hi,s.sum(),np.std(res[s])),res[s].round(2))
r17=ap('vst/14_32_05_540.fits');zp=np.median((r17/r)[f&(G<17.5)]);print('our star in r, July 2017 against June 2018: %.2f mag brighter'%(2.5*np.log10(r17[i0]/r[i0]/zp)),'field scatter %.3f'%np.std(2.5*np.log10((r17/r)[f&(G<17.5)]/zp)))
