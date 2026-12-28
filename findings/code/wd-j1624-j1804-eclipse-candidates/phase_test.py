"""Keep one phase offset per star across all extra sectors. Run after check_tess.py."""
from pathlib import Path
import sys, io, zipfile
import numpy as np
import pandas as pd
from astropy.io import fits
from check_tess import check

ROOT = Path(__file__).resolve().parent
GRID = 8192

def score(row, cache):
    name = row['star'].split()[-1][:5]
    path = cache / f"{name}_s{row['sector']}.zip"
    t, flux = check(row, path, series=True)
    with zipfile.ZipFile(path) as z:
        member = next(n for n in z.namelist() if n.endswith('.fits'))
        with fits.open(io.BytesIO(z.read(member))) as hd:
            exposure = hd[1].header['TIMEDEL'] * 1440
    period, t0, width = (row[k] for k in ('period_d','mid_eclipse_bjd_tdb','length_min'))
    cycles = (t-t0)/period
    angle = 2*np.pi*cycles
    q = np.linalg.qr(np.stack([np.ones_like(angle), np.cos(angle), np.sin(angle),
                               np.cos(2*angle), np.sin(2*angle)], axis=1))[0]
    residual = (flux-q@(q.T@flux))/flux.std()
    phase = cycles - np.rint(cycles)
    values = []
    for shift in np.array_split(np.arange(GRID)/GRID, 128):
        delta = phase[None,:] - shift[:,None]
        distance = np.abs(delta - np.rint(delta))*period*1440
        h = np.clip((width+exposure)/2-distance, 0, min(width,exposure))/exposure
        norm = np.sqrt((h*h).sum(1)-((h@q)**2).sum(1))
        values.append((h@residual)/norm)
    return np.concatenate(values)

def run(cache):
    data = pd.read_csv(ROOT/'tess_checks.csv')
    records = []
    for star, group in data[data['sample']=='extra'].groupby('star'):
        a = np.stack([score(row, cache) for row in group.to_dict('records')])
        combined = a.sum(0)/np.sqrt(len(a))
        count = int((combined>=combined[0]).sum())
        records.append([star, len(a), combined[0], count, GRID, count/GRID])
    result = pd.DataFrame(records, columns='star sectors signed_score at_least_observed grid phase_fraction'.split())
    result = result.sort_values('phase_fraction')
    result['holm_fraction'] = (result.phase_fraction*np.arange(len(result),0,-1)).cummax().clip(upper=1)
    expected = pd.read_csv(ROOT/'extra_tests.csv').set_index('star')
    np.testing.assert_allclose(result.signed_score,expected.loc[result.star,'signed_score'],atol=1e-5)
    result.to_csv(sys.stdout,index=False,float_format='%.11g')

if __name__ == '__main__':
    run(Path(sys.argv[1] if len(sys.argv)>1 else 'cutouts'))
