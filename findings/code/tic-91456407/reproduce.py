"""Reproduce the TIC 91456407 local fit and diagnostics using NumPy, SciPy and pandas.

Run python3 reproduce.py to use the attached tables. For independent pixel tests,
download 9x9 cutouts from the URL below for sectors 54,75,81,82 (change sector),
unzip to a single directory, then run python3 reproduce.py FITS_DIR.

https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=302.247802&dec=31.276594&y=9&x=9&units=px&sector=54
https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20302.247833%2031.276621%200.003&FORMAT=CSV

ZTF selection: MJD < 60968, catflags=0, fields 686/687. For red.csv require
0 < magerr < 0.16. Columns named by separation are simultaneous comparison
star magnitudes minus their respective OID medians >0.15 d from both centers.
Control pairs (686,687) in ascending separation:
686201100000147,687204200038104 / 686201100034794,687204200001113 /
686201100034783,687204200060956. Green retains all unflagged target detections.
Times use HJD - 2400000.5 for ZTF. TESS time alignment is approximate.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from pixel import PERIOD, PHASE, T0
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent


def offset(t, epoch=T0, period=PERIOD, phase=PHASE):
    cycles = (t - epoch) / period
    return ((cycles + .5) % 1 - .5) * period, ((cycles - phase + .5) % 1 - .5) * period


def model(t, epoch, period, phase, wa, wb, da, db, baseline):
    a, b = offset(t, epoch, period, phase)
    return baseline + da*np.exp(-.5*(a/wa)**2) + db*np.exp(-.5*(b/wb)**2)


def fit(t, y, start):
    return least_squares(lambda x: model(t, *x) - y, start, loss='soft_l1', f_scale=.02,
                         x_scale='jac', xtol=1e-13, ftol=1e-13).x


def minimum_distance(t):
    a, b = offset(t)
    return np.minimum(abs(a), abs(b))


def analyse():
    r = pd.read_csv(HERE / 'red.csv')
    t = r.hmjd.to_numpy()
    y = (r.mag - r.groupby('oid').mag.transform('median')).to_numpy()
    x = fit(t, y, [59373.37, 10.3455, .515, .04, .04, .65, .55, 0.])
    print('HMJD, P, phase, Gaussian widths (d), depths (mag), baseline', x)
    pred = model(t, *x)
    nights = t.astype(int)
    omit = np.unique(nights[pred > .03])
    periods = [fit(t[nights != k], y[nights != k], x)[1] for k in omit]
    print('Local leave-one-night-out range (d)', min(periods), max(periods))
    single = least_squares(lambda z: model(t, z[0], z[1], .5, z[2], .04, z[3], 0., z[4])-y,
                           [x[0], x[1]/2, .05, .55, 0], loss='soft_l1', f_scale=.02, x_scale='jac')
    print('RMS (mag), single locally near P/2 and double',
          np.sqrt(np.mean(single.fun**2)), np.sqrt(np.mean((y-pred)**2)))
    print('Additional r dips >0.23 mag where predicted depth <=0.12 mag',
          sum((pred-x[-1] <= .12) & (y > .23)))
    dt = minimum_distance(t)
    r['target'] = r.mag - r.mag.where(dt > .15).groupby(r.oid).transform('median')
    core = r.loc[dt < .05, ['target', '4.62as', '6.49as', '9.94as']]
    print('Core r (mag)', core.agg(['count', 'median', 'min', 'max']), sep='\n')
    g = pd.read_csv(HERE / 'green.csv')
    g['delta'] = g.mag - g.groupby('oid').mag.transform('median')
    print('Core g (all errors)', g[minimum_distance(g.hmjd) < .05].to_string(index=False), sep='\n')
    data = pd.read_csv(HERE / 'aperture.csv')
    real = data.loc[data.shift_d == 0, 'sum3x3']
    controls = data.loc[data.shift_d > 0, 'sum3x3']
    print('3x3 aperture, positive/usable, median e-/s, control count, max median',
          sum(real > 0), len(real), real.median(), len(controls), controls.max())
    return x


if __name__ == '__main__':
    analyse()
    if len(sys.argv) > 1:
        import alias_tess
        import pixel
        pixel.main(Path(sys.argv[1]))
        alias_tess.main(Path(sys.argv[1]))
