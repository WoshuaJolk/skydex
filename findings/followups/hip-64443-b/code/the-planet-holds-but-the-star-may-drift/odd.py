# the 2006-02-22 spectrum: compare every header value and the shift per wavelength with its neighbours; moon position
import glob,numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,get_body,EarthLocation,AltAz
import astropy.units as u
from astropy.utils import iers; iers.conf.auto_download=False
loc=EarthLocation.from_geodetic(-70.73,-29.26,2400); sc=SkyCoord(198.1245*u.deg,-34.756*u.deg); K=['SNR','AIRMASS']
for f in sorted(glob.glob('sp/ADP*.fits')):
    H=fits.open(f)[0].header; t=Time(H['MJD-OBS']+H['EXPTIME']/172800,format='mjd'); m=get_body('moon',t,loc); s=get_body('sun',t,loc); al=lambda x:x.transform_to(AltAz(obstime=t,location=loc)).alt.deg
    ph=m.separation(s).deg; q=lambda k:H.get('ESO QC '+k,float('nan'))
    print(H['DATE-OBS'][:16],'snr %.0f rv %.1f berv %.1f | star alt %.0f moon sep %.0f alt %.0f elong %.0f | sun alt %.0f | drift %.1f +- %.2f contr %.1f fwhm %.2f wave dT %.2f'%(H['SNR'],q('CCF RV')*1000,q('BERV'),al(sc),m.separation(sc,origin_mismatch='ignore').deg,al(m),ph,al(s),q('DRIFT DET0 MEAN'),q('DRIFT DET0 MEAN_ERR'),q('CCF CONTRAST'),q('CCF FWHM'),q('WAVE_A DELTA_T')), 'fail:',[k for k in H if k.endswith('CHECK') and H[k]!=1][:6])
