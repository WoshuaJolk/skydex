# speeds and line shapes from the HARPS pipeline packages -> spd.csv
import tarfile,glob,io,numpy as np
from astropy.io import fits
o=[]
for f in sorted(glob.glob('anc/*.tar')):
    T=tarfile.open(f); g=lambda s:[m for m in T.getmembers() if s in m.name][0]
    c=fits.open(io.BytesIO(T.extractfile(g('ccf_G2_A.fits')).read()))[0].header; b=fits.open(io.BytesIO(T.extractfile(g('bis_G2_A.fits')).read()))[0].header; k='HIERARCH ESO DRS '
    o.append((c[k+'BJD'],c[k+'CCF RVC']*1e3,c.get(k+'DVRMS',c.get(k+'CCF NOISE',0)*1e3),b[k+'BIS SPAN']*1e3,c[k+'CCF FWHM']*1e3,c[k+'CCF CONTRAST'],c[k+'SPE EXT SN50'],c.get(k+'DRIFT SPE RV',0) or 0,c.get(k+'CCF MASK','')))
o.sort(); open('spd.csv','w').write('bjd,rv,err,bis,fwhm,contrast,snr50,drift\n'+''.join(','.join(f'{x:.5f}' for x in r[:8])+'\n' for r in o)); a=np.array([r[:8] for r in o]); 
for r in o: print('%.4f rv %.1f err %.1f bis %.1f fwhm %.0f con %.2f snr %.0f drift %.2f %s'%r)
k=a[:,6]>20; print(len(a),k.sum(),'scatter',a[k,1].std(ddof=1),'median err',np.median(a[k,2]))
