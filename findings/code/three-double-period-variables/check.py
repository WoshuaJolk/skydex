from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle

HERE = Path(__file__).resolve().parent
catalog = pd.read_csv(HERE / 'catalog.csv', dtype={'gaia_dr4_id': str})
freq = {r.gaia_dr4_id[:4]: 1440 / np.array([r.primary_min, r.secondary_min])
        for r in catalog.itertuples()}

def load():
    pieces = [pd.read_csv(HERE / p) for p in
              ['optical.csv', 'tess.csv', 'sectors4607.csv', 'sector80.csv', 'sectors8588.csv']]
    return {k: v[['time_d', 'value', 'error']].to_numpy().T
            for k, v in pd.concat(pieces).groupby('series')}

def matrix(t, fs):
    return np.column_stack([np.ones(len(t))] +
                           [fn(2*np.pi*f*t) for f in fs for fn in (np.cos, np.sin)])

def solve(X, y, e, train):
    return np.linalg.lstsq(X[train]/e[train,None], y[train]/e[train], rcond=None)[0]

def params(key):
    a, b = freq[key[:4]]
    fs = [a, 2*a, a/2, 1.5*a]
    if '_z' in key:
        fs += [1.00273791, 2.00547582]
    return fs, b

def rss(t, y, e, fs, train=None):
    if train is None:
        train = np.ones(len(t), dtype=bool)
        test = train
    else:
        test = ~train
    X = matrix(t, fs)
    z = (y - X @ solve(X, y, e, train))[test] / e[test]
    return z @ z

def search(t, y, e, hi):
    """Scan independently of the frequencies in catalog.csv."""
    periodogram = LombScargle(t, y, e)
    step = 1 / (7*np.ptp(t))
    best = -np.inf
    for start in np.arange(.2, hi, 170000*step):
        grid = start + step*np.arange(170000)
        grid = grid[grid <= hi]
        if not grid.size:
            continue
        power = periodogram.power(grid, method='fast', assume_regular_frequency=True,
                                  method_kwds={'trig_sum_kwds': {'oversampling': 8}})
        j = np.nanargmax(power)
        if power[j] > best:
            best, center = power[j], grid[j]
    result = minimize_scalar(lambda x: -periodogram.power(center+x, method='cython'),
                             bounds=(-2*step, 2*step), method='bounded',
                             options={'xatol': 1e-11})
    return center+result.x, -result.fun

def measure(k, arr, blind):
    t, y, e = arr
    t = t-t.mean()
    y = y-np.median(y)
    fs, b = params(k)
    a = fs[0]
    common = fs[:2] + fs[4:]
    full = rss(t, y, e, fs+[b])
    gain = 1-full/rss(t, y, e, fs)
    odd = 1-full/rss(t, y, e, common+[b])
    result = dict(series=k, n=len(t), gain=gain, odd_gain=odd)
    if k.startswith('4567'):
        fs += [19.518668552785233]
        result['gain73'] = 1-rss(t,y,e,common+[b,fs[-1]])/rss(t,y,e,common+[b])
    first = t < np.median(t)
    for label, mask in [('forward',first),('reverse',~first)]:
        result[label] = 1-rss(t,y,e,fs+[b],mask)/rss(t,y,e,fs,mask)
    if blind:
        limit = 70 if k.endswith('S52') else 100
        f1, p1 = search(t,y,e,limit)
        X = matrix(t,[f1])
        z = y-X@solve(X,y,e,slice(None))
        f2, p2 = search(t,z,e,limit)
        result.update(first_min=1440/f1, first_power=p1,
                      residual_min=1440/f2, residual_power=p2)
    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--quick',action='store_true',help='Only test the Gaia frequencies')
    opt = parser.parse_args()
    series = load()
    out = pd.DataFrame([measure(k, v, not opt.quick) for k, v in series.items()])
    if not opt.quick:
        assert out[['first_min', 'residual_min']].notna().all().all()
        for k in ('4607s53', '4607s79', '4607s80'):
            row = out.loc[out.series == k].iloc[0]
            span = np.ptp(series[k][0])
            assert abs(1440 / row.residual_min - freq['4607'][1]) * span < 1
    print(out.to_csv(index=False), end='')
