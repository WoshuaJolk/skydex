"""MAXI/GSC event files (one per day and sky tile) from NASA's public bucket, 2-20 keV, one connection.
usage: maxi_download.py OUTDIR TILE [first MJD] [last MJD]      tiles used: 581 and 550 (549 for two of the empty places); HEALPix ring, nside 8"""
import sys, os, io, gzip, time, http.client, numpy as np
from astropy.io import fits
out, tile = sys.argv[1], int(sys.argv[2]); a, b = (int(x) for x in (sys.argv[3:5] or (55050, 61400))); os.makedirs(out, exist_ok=True); con = None
C = ['TIME', 'CAMERAID', 'RA', 'DEC', 'PI', 'QUAL_EVT', 'COLPHI']
def get(p):
    global con
    for k in range(6):
        try:
            if con is None: con = http.client.HTTPSConnection('nasa-heasarc.s3.amazonaws.com', timeout=60)
            con.request('GET', p, headers={'User-Agent': 'generic-astro-client/1.0'}); r = con.getresponse(); d = r.read()
            if r.status == 200: return d
            if r.status in (403, 404): return None          # no file for that day
        except Exception: con = None
        time.sleep(2 * (k + 1))
    raise SystemExit('failed ' + p)
for m0 in range(a // 50 * 50, b, 50):
    f = f'{out}/t{tile}_{m0}.npz'; acc = {c: [] for c in C}
    if os.path.exists(f): continue
    for m in range(max(a, m0), min(b, m0 + 50)):
        d = get(f'/maxi/data/obs/MJD{m // 1000 * 1000}/MJD{m}/events/gsc_low/mx_mjd{m}_gsc_low_{tile:03d}.evt.gz')
        if d is None: continue
        d = fits.open(io.BytesIO(gzip.decompress(d)))[1].data
        if len(d): k = (d['PI'] >= 40) & (d['PI'] < 400); [acc[c].append(np.asarray(d[c][k])) for c in C]
    np.savez_compressed(f, **{c: np.concatenate(v) if v else np.zeros(0) for c, v in acc.items()}); print(m0, flush=True)
