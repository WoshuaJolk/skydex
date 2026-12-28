"""Run after confirm.py. Uninterpolated, single-detector aperture check."""
import csv
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
from astropy import units as u
center=SkyCoord(42.24015889,-60.90097201,unit='deg')
with open('native.csv','w',newline='') as out:
 w=csv.writer(out)
 w.writerow(['id','date_utc','inner_ADU','target_ADU','outer_ADU','contrast_ADU','N_inner','N_target','N_outer'])
 for row in csv.DictReader(Path(__file__).with_name('frames.csv').open()):
    k=row['id']
    a,h=fits.getdata(f'd{k}.fits',header=True)
    y,x=np.indices(a.shape)
    sky=WCS(h).pixel_to_world(x,y)
    r=center.separation(sky).arcsec
    pa=center.position_angle(sky).deg
    bands=[a[(abs(r-c)<.15)&(pa>=110)&(pa<164)] for c in (2.1,2.5,2.9)]
    vals=np.array([np.nanmedian(b) for b in bands],dtype=float)
    w.writerow([k,h['DATE-OBS'],*vals.round(4),round(vals[1]-.5*(vals[0]+vals[2]),4),*map(len,bands)])
