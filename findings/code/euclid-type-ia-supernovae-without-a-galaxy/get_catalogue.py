"""Fetches the Euclid DR1 catalogue rows within 60 arcsec of one place, from ESA's public table service. Standard library only.
usage: python get_catalogue.py NAME RA_DEG DEC_DEG   -> catalogue/NAME.csv   (one request at a time, please)"""
import os
import sys
import urllib.parse
import urllib.request

COLUMNS = ('object_id,right_ascension,declination,vis_det,flux_vis_2fwhm_aper,fluxerr_vis_2fwhm_aper,flux_segmentation,semimajor_axis,'
           'ellipticity,position_angle,point_like_prob,mumax_minus_mag,spurious_flag,gaia_id')
name, ra, dec = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
os.makedirs('catalogue', exist_ok=True)
for table in ('wide_survey', 'wide_mode', 'deep_mode'):  # rows are split over three tables; we asked the deep one first for deep fields
    query = (f"SELECT {COLUMNS} FROM dr1.mer_catalogue_{table} WHERE "
             f"CONTAINS(POINT('ICRS',right_ascension,declination),CIRCLE('ICRS',{ra:.6f},{dec:.6f},{60 / 3600:.6f}))=1")
    data = urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=query)).encode()
    request = urllib.request.Request('https://eas.esac.esa.int/tap-server/tap/sync', data=data, headers={'User-Agent': 'generic-astro-client/1.0'})
    text = urllib.request.urlopen(request, timeout=110).read().decode()
    if text.count('\n') > 1:
        break
open(f'catalogue/{name}.csv', 'w').write(text)
print(name, table, text.count('\n') - 1, 'rows')
