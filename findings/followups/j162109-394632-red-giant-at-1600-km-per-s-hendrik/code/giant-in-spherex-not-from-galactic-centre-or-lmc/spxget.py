"""SPHEREx level-2 cutouts (bands 1-4) round J1621, one request at a time; keeps only nearby PSF zones."""
import csv,io,os,time,warnings,requests,numpy as np
warnings.simplefilter('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy import log; log.setLevel('ERROR')
O=os.environ.get('DATA','data')+'/spx/'; RA,DE=245.29,39.775719
R=[r for r in csv.DictReader(open(O+'frames.csv')) if r['energy_bandpassname'][-1] in '1234']; s=requests.Session(); t0=time.time(); ok=bad=0
for n,r in enumerate(R):
    p=r['uri'].replace('ibe/data/',''); fn=O+'cut/'+os.path.basename(p).replace('.fits','_cut.fits')
    if os.path.exists(fn): ok+=1; continue
    for a in range(3):
        try:
            q=s.get('https://irsa.ipac.caltech.edu/ibe/cutout',params=dict(ra=RA,dec=DE,size=0.07,path=p),timeout=120); q.raise_for_status(); h=fits.open(io.BytesIO(q.content)); hd=h['IMAGE'].header
            x,y=WCS(hd).all_world2pix(RA,DE,0); xa,ya=x+1-hd['CRPIX1A'],y+1-hd['CRPIX2A']; e=h['EPSF'].data
            k=np.argsort((e['XCENTER']-xa)**2+(e['YCENTER']-ya)**2)[:4]
            fits.HDUList([h[0],h['IMAGE'],h['FLAGS'],h['VARIANCE'],h['ZODI'],fits.BinTableHDU(e[k],header=h['EPSF'].header,name='EPSF'),h['WCS-WAVE']]).writeto(fn+'.tmp',overwrite=True); os.replace(fn+'.tmp',fn); ok+=1; break
        except Exception as x:
            err=repr(x)[:150]; time.sleep(60 if '503' in err or '429' in err else 5)
    else: bad+=1; print('FAIL',p,err,flush=True)
    if n%20==0: print(n,len(R),ok,bad,len(q.content),round(time.time()-t0),'s',flush=True)
    time.sleep(.3)
print('done',ok,bad,round(time.time()-t0))
