"""Download DESI DR1 night-sky spectra (petal 0, blue arm) and keep the median over the fibres.
usage: uv run --with numpy,astropy python fetch_sky.py [first_n]     (all 3,753 exposures: about 19 GB of traffic; files go to ./sky/)
Reads only the public Amazon copy of DESI DR1. One connection."""
import csv, gzip, io, os, sys, urllib.request
import numpy as np
from astropy.io import fits
os.makedirs('sky', exist_ok=True)
rows = [r for r in csv.DictReader(open('exposures.csv')) if r['fit1']]
for r in rows[:int(sys.argv[1]) if len(sys.argv) > 1 else None]:
    e = f"{int(r['expid']):08d}"; out = f'sky/{e}.npz'
    if os.path.exists(out): continue
    u = f"https://desidata.s3.amazonaws.com/dr1/spectro/redux/iron/exposures/{r['night']}/{e}/sky-b0-{e}.fits.gz"
    b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'generic-astro-client/1.0'}), timeout=120).read()
    h = fits.open(io.BytesIO(gzip.decompress(b)))
    good = (h['IVAR'].data > 0).sum(1) > 1000
    np.savez(out, med=np.median(h['SKY'].data[good], axis=0).astype('f4'), heliocor=h[0].header['HELIOCOR'])
    print(e, 'saved', flush=True)
