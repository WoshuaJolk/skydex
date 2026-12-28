"""TESScut times: which point on the sky was the light-travel correction made for? Compare TIMECORR with the value for the star itself."""
import glob,sys,re,numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric,SkyCoord
import astropy.units as u
from astropy.utils import iers
iers.conf.auto_download=False
def corr(t,ra,de):   # days, Earth's centre (TESS is within 1.3 light seconds of it)
    g=np.linspace(t.min(),t.max(),60);r=get_body_barycentric('earth',Time(g+2457000,format='jd',scale='tdb'),ephemeris='builtin').xyz.to_value(u.au);n=SkyCoord(ra*u.deg,de*u.deg).cartesian.xyz.value;return np.interp(t,g,n@r*499.004784/86400)
def shift(f,ra,de):  # days to add to the TIME column
    h=f[1].data;t=np.array(h['TIME'],float);c=np.array(h['TIMECORR'],float);k=np.isfinite(t)&(c!=0);o=np.zeros(len(t));q=corr(t[k],ra,de)-c[k];o[k]=q;return o,k
if __name__=='__main__':
    for d,ra,de in(('g',88.612134,-27.113713),('h',301.12366,-68.709911)):
        for p in sorted(glob.glob(f'tc{d}/s*/*.fits'),key=lambda p:int(re.search(r'/s(\d+)/',p)[1])):
            f=fits.open(p);o,k=shift(f,ra,de);s=re.search(r'/s(\d+)/',p)[1];x=np.array(f[1].data['TIMECORR'],float);print(d,'S'+s,'correction in file %.1f..%.1f s; to add for the star %+.1f .. %+.1f s'%(x[k][0]*86400,x[k][-1]*86400,o[k][0]*86400,o[k][-1]*86400))
