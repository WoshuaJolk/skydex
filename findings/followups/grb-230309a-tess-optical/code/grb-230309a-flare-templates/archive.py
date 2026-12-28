"""Optional retrieval and verification of public data. Use a fresh directory."""
import hashlib
from pathlib import Path
import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent


def fetch(raw):
    import requests
    raw.mkdir(parents=True, exist_ok=True)
    for r in pd.read_csv(D/'inputs.csv').itertuples():
        path = raw/(r.job+'.raw')
        if not path.exists():
            print('Getting', r.job)
            res = requests.get(r.url, timeout=120)
            res.raise_for_status()
            path.write_bytes(res.content)


def check(raw):
    from astropy.io import fits, votable
    for r in pd.read_csv(D/'inputs.csv').itertuples():
        path = raw/(r.job+'.raw')
        h = hashlib.sha256(path.read_bytes()).hexdigest()
        if r.job in ('ti','fl','tab'):
            assert h == r.sha256, 'Flare archive changed'
        elif h != r.sha256:
            print('Byte difference for', r.job, 'checking derived numbers')
    with (raw/'a2.raw').open() as f:
        w = [float(line.split()[22]) for line in f if line.startswith(' ')]
    assert len(w) == 3797
    np.testing.assert_allclose(sorted(set(w)),pd.read_csv(D/'neowise.csv').mjd,rtol=0,atol=1e-8)
    pixels = fits.getdata(raw/'alt1.raw').astype(float)
    y,x = np.indices((230,230))
    radius = .262 * np.hypot(x-114.5,y-114.5)
    for r in pd.read_csv(D/'field.csv').itertuples():
        a = pixels['griz'.index(r.band)]
        z = np.nanmedian(a[(radius>12) & (radius<29)])
        v = a[radius<=r.radius]
        np.testing.assert_allclose(np.array([v.sum(), (v-z).sum()])*3.631,
                                   [r.raw_uJy, r.median_removed], atol=1e-5)
    def mean_flux(name):
        data = votable.parse_single_table(str(raw/(name+'.raw'))).array
        wave = np.array(data['Wavelength'])*1e-10
        weight = np.array(data['Transmission'])/wave
        f = 1/(wave**3*np.expm1(.01438776877/(wave*temp)))
        return np.trapezoid(f*weight,wave)/np.trapezoid(weight,wave)
    for temp,ratio in [(1800,.48208),(10000,1.15818)]:
        np.testing.assert_allclose(mean_flux('tessresp')/mean_flux('decamz'),ratio,atol=.0001)


if __name__ == '__main__':
    import sys
    folder = Path(sys.argv[1])
    fetch(folder)
    check(folder)
