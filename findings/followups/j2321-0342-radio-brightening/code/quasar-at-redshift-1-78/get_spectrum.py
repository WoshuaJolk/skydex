"""Loads the DESI spectrum from NOIRLab's SPARCL service and writes spectrum.csv. Plain Python, one request. Run: python3 get_spectrum.py"""
import csv, json, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ID = 'c0a7c375-8837-11ef-8bce-525400f334e1'  # from get_entry.py
url = 'https://astrosparcl.datalab.noirlab.edu/api/spectras/?include=flux,wavelength,ivar,redshift,sparcl_id,targetid,dateobs_center,spectype&format=json'
q = urllib.request.Request(url, json.dumps([ID]).encode(), {'Content-Type': 'application/json', 'User-Agent': 'catalog-check/1.0'})
r = [x for x in json.loads(urllib.request.urlopen(q, timeout=100).read()) if 'flux' in x][0]
print({k: v for k, v in r.items() if not isinstance(v, list)})
with open(os.path.join(HERE, 'spectrum.csv'), 'w', newline='') as f:
    out = csv.writer(f, lineterminator='\n')
    out.writerow(['wavelength_A', 'flux', 'error'])
    for w, y, iv in zip(r['wavelength'], r['flux'], r['ivar']):
        out.writerow(['%.1f' % w, '%.5f' % y, '%.5f' % iv ** -0.5 if iv > 0 else ''])
print(len(r['flux']), 'points')
