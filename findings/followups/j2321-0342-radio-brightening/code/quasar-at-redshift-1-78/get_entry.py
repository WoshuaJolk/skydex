"""Asks NOIRLab's SPARCL service which spectra lie within 2 arcseconds of the place. Plain Python, one request. Run: python3 get_entry.py"""
import json, math, urllib.request

RA, DEC, R = 350.3324037, -3.7116053, 2 / 3600
r = R / math.cos(math.radians(DEC))
ask = {'outfields': ['sparcl_id', 'ra', 'dec', 'data_release', 'spectype', 'redshift', 'redshift_err', 'redshift_warning', 'dateobs_center', 'targetid', 'survey', 'program', 'specprimary'],
       'search': [['ra', RA - r, RA + r], ['dec', DEC - R, DEC + R]]}
q = urllib.request.Request('https://astrosparcl.datalab.noirlab.edu/api/find/?limit=20', json.dumps(ask).encode(), {'Content-Type': 'application/json', 'User-Agent': 'catalog-check/1.0'})
for row in json.loads(urllib.request.urlopen(q, timeout=100).read())[1:]:
    print(json.dumps(row, indent=1))
