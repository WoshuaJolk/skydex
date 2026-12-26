"""Download public MAST TESScut and STScI calibration files. No credentials."""
from io import BytesIO
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from zipfile import ZipFile
import time, re, os
from astropy.io import fits
import numpy as np

# TIC v8 centers for TESScut, not astrometric measurements.
CANDIDATE = 453557701
POSITIVE = 268751602
TARGETS = {
    CANDIDATE: (154.8244193, -72.9062347, [64,65]),
    98018991: (234.4518205, -54.3782878, [65,102,103]),
    349732193: (282.7074866, -12.3366005, [80,92]),
    439777534: (196.0901863, -63.9319643, [64,65,99,100,101]),
    53832651: (158.4388624, -31.3142316, [63,90,99,100,110]),
    POSITIVE: (31.565843, -19.1239563,[97]),
}
# Unrelated field controls from a 0.4-degree TIC cone. Gaia DR2 IDs per TIC v8.
LOCAL = {
    5229917668448078592: (154.3047993, -72.8681982, [64,65]),
    5229859806648593024: (155.0860811, -73.1802773, [64,65]),
    5229855442962079872: (155.6482808, -73.0770260, [64,65]),
    5229922135214346496: (154.8738060, -72.7610403, [64,65]),
}
STARS = {**TARGETS, **LOCAL}
ROOT = 'https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s0004/'
CUT = 'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?'
def stamp(data, tid, sec):
    return data/f'{"c" if tid in LOCAL else "s"}{sec:03}_{tid}.fits'
def bracket(c, grid):
    j = np.clip(np.searchsorted(grid,c), 1, len(grid)-1)
    a = np.clip((c-grid[j-1])/(grid[j]-grid[j-1]), 0., 1.)
    return ((grid[j-1],1-a),(grid[j],a))
def prffiles(path):
    """Bilinear interpolation for the stamp center on the detector."""
    with fits.open(path) as f:
        cam,ccd = f[0].header['CAMERA'], f[0].header['CCD']
        col,row = f[1].header['1CRV5P']+5, f[1].header['2CRV5P']+5
    for i,a in bracket(col,[45,557,1069,1580,2092]):
        for j,b in bracket(row,[1,513,1025,1536,2048]):
            yield f'cam{cam}_ccd{ccd}',f'-prf-{cam}-{ccd}-row{j:04}-col{i:04}.fits',a*b
def download(url):
    for n in range(3):
        try:
            with urlopen(url,timeout=150) as r:
                return r.read()
        except OSError:
            if n==2: raise
            time.sleep(5+10*n)
def fetch(data):
    data.mkdir(parents=True,exist_ok=True)
    dirs={}
    for tid,(ra,dec,sectors) in STARS.items():
        for sec in sectors:
            path=stamp(data,tid,sec)
            if not path.exists():
                print('Requesting', path.name, flush=True)
                params=dict(ra=ra,dec=dec,y=11,x=11,units='px',sector=sec)
                with ZipFile(BytesIO(download(CUT+urlencode(params)))) as z:
                    member, = [m for m in z.infolist() if m.filename.endswith('.fits') and m.file_size<80_000_000]
                    blob=z.read(member)
                    assert blob.startswith(b'SIMPLE  =')
                    path.write_bytes(blob)
                time.sleep(1.25)
            for folder,suffix,_ in prffiles(path):
                dest=data/('p'+suffix)
                if dest.exists(): continue
                if folder not in dirs:
                    dirs[folder]=download(ROOT+folder+'/').decode()
                m=re.search('tess[0-9]+'+re.escape(suffix),dirs[folder])
                if m is None: raise ValueError(suffix)
                blob=download(ROOT+folder+'/'+m.group())
                assert blob.startswith(b'SIMPLE  =')
                dest.write_bytes(blob)
                time.sleep(.5)
if __name__=='__main__': fetch(Path('data'))
