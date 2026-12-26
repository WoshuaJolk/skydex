"""measure.py TARGET.fits STAR1.fits STAR2.fits EXPOSURE : extra light in one exposure of an SDSS spectrum ("full" files spec-PLATE-MJD-FIBRE.fits with the single exposures)
STAR1, STAR2: standard stars (OBJTYPE SPECTROPHOTO_STD) of the same plate, night and spectrograph (fibres 1-500 or 501-1000 in BOSS, 1-320 or 321-640 in SDSS-I/II).
The pipeline multiplies each exposure so that all exposures of a fibre agree, which hides a passing asteroid. So: go back to detected electrons (flux / calib), then calibrate with the two stars.
Example (gives signal 601 for asteroid (41768) 2000 VB37; the files are at data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/spectra/full/3647/):
  uv run --with numpy,astropy python measure.py spec-3647-56219-0802.fits spec-3647-56219-0816.fits spec-3647-56219-0844.fits 00149387"""
import sys,numpy as np
from astropy.io import fits
BANDS={'B':(4300,5500),'R':(6400,7500)}; SCATTER={'B':.037,'R':.041}  # usual change of a BOSS target from exposure to exposure; SDSS-I/II: .024, .020
def mean(l,y,iv,b):
    m=(l>b[0])&(l<b[1])&(iv>0); y,iv=y[m],iv[m]; r=y-np.median(y); k=abs(r)<6*1.4826*np.median(abs(r-np.median(r))); return y[k].mean(),np.sqrt((1/iv[k]).sum())/k.sum()
def read(f):
    h=fits.open(f); E={'B':{},'R':{}}
    for x in h[4:]:
        a=x.name[0]
        if a in 'BR' and '-' in x.name:
            d=x.data; c=d['calib'].astype(float); g=(d['ivar']>0)&(c>0); E[a][x.name.split('-')[1]]=mean(10**d['loglam'][g].astype(float),d['flux'][g]/c[g],d['ivar'][g]*c[g]**2,BANDS[a])
    c=h[1].data; return E,{a:mean(10**c['loglam'].astype(float),c['flux'].astype(float),c['ivar'].astype(float),BANDS[a])[0] for a in 'BR'}
target,*stars,exposure=sys.argv[1:]; T,_=read(target); K=[read(s) for s in stars]; total=0; print('exposure excluded from the comparison: only',exposure,'(leave neighbours out by hand if a slow asteroid also touched them)')
for a in 'BR':
    F={}
    for ex,(e,s) in T[a].items():
        g=np.exp(np.mean([np.log(c[a]/k[a][ex][0]) for k,c in K if ex in k[a]])); F[ex]=(e*g,s*g)
    o=np.array([v for k,v in F.items() if k!=exposure]); w=1/(o[:,1]**2+(SCATTER[a]*np.median(abs(o[:,0])))**2); ref=(o[:,0]*w).sum()/w.sum(); f,s=F[exposure]; S=(f-ref)/np.sqrt(s**2+1/w.sum()+(SCATTER[a]*ref)**2); total+=S; print(a,'other exposures %.3f, this one %.3f, extra %.3f (1e-17 erg/s/cm2/A), %.1f sigma'%(ref,f,f-ref,S))
print('signal %.1f'%(total/2**.5),'(detected: above 4, both arms above 1, brightest exposure)')
