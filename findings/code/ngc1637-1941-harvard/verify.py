"""Rebuild the NGC 1637 photometric estimates from the bundled reduced data.
Requires Python 3, NumPy and SciPy. No network access.
"""
from datetime import datetime
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / (name + '.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


def refit(plate, profiles):
    """Fit a shared saturation curve to the comparison-star rings on one plate."""
    r = [s for s in profiles if s['plate'] == plate]
    assert r[-1]['star'] == 'target'
    used = [s for s in r[:-1] if 12.4 < float(s['B']) < 16.5]
    b = np.array([float(s['B']) for s in used])
    color = np.array([float(s['color']) for s in used])
    sky = np.array([float(s['sky']) for s in used])[:, None]
    rings = np.array([[float(s['ring' + str(j)]) for j in range(6)] for s in used + [r[-1]]])

    def residual(u):
        ceiling, gamma, c = u[:3]
        flux = -.4 * np.log(10) * (b - 15 - c * (color - .65))
        w = np.exp(gamma * (u[3:] + flux[:, None]))
        return ((sky + (ceiling - sky) * w / (1 + w) - rings[:-1]) / 100).ravel()

    start = [8100, 1, -.2, 1, 0, -1, -2, -3, -5]
    bounds = ([7450, .45, -1] + [-11]*6, [9400, 2.5, 1] + [10]*6)
    u = least_squares(residual, start, bounds=bounds, loss='soft_l1',
                      x_scale='jac', max_nfev=80).x
    ceiling, gamma = u[:2]
    field = np.median([float(s['sky']) for s in r[:-1]])
    local = float(r[-1]['sky'])
    host = max(0., (local - field) / max(ceiling - local, 1)) ** (1 / gamma)

    def relative_flux(x):
        f = np.exp(u[3:]) * x[0] + host
        w = np.sign(f) * abs(f)**gamma
        return (field + (ceiling - field)*w/(1 + np.maximum(0, w)) - rings[-1]) / 100

    flux = least_squares(relative_flux, [1.], loss='soft_l1', bounds=(-.4, 50), max_nfev=60).x[0]
    return 15 - 2.5 * np.log10(flux)


def main():
    profiles, estimates, samples = map(read, ('rings', 'photometry', 'calibrations'))
    dates = [datetime.fromisoformat(s['date'].replace('Z', '+00:00')) for s in estimates]
    t = np.array([(d - dates[0]).total_seconds()/86400 for d in dates])
    n = 50000
    rng = np.random.default_rng(20261223)
    start = rng.uniform(-.2, .8, n)
    end = np.clip(start + rng.uniform(-.25, 1, n), -.3, 1.7)
    common = rng.normal(0, .30, n)
    camera = {s: rng.normal(0, .12, n) for s in ('ma', 'br', 'rl')}
    draws = {}
    for i, row in enumerate(estimates):
        plate = row['plate']
        mag = refit(plate, profiles)
        assert abs(mag - float(row['mag_ref'])) < .002, (plate, mag)
        color = start + (end - start) * t[i] / t[-1]
        boot = np.array([[float(s['mag']), float(s['color_term'])]
                         for s in samples if s['plate'] == plate])
        assert len(boot) == 250
        v, c = boot[rng.integers(len(boot), size=n)].T
        v += mag - np.median(boot[:, 0])
        noise = max(float(row['loo_68']), .12 if plate.startswith('ma') else .25)
        draws[plate] = v + c*(color - .65) + common + camera[plate[:2]] + rng.normal(0, noise, n)
    for r in read('lightcurve'):
        q = np.mean([draws[p] for p in r['plates'].split()], axis=0)
        pct = np.percentile(q, [2.5, 16, 50, 84, 97.5])
        assert np.allclose(pct, [float(r[k]) for k in ('p025','p16','p50','p84','p975')], atol=.002)
        print(r['utc'], r['use'], 'B-equivalent percentiles', np.round(pct, 3))

    primary = [r for r in read('plates') if r['use'] == 'primary']
    print('Retained nights', len(primary), 'max. offset (arcsec)',
          max(float(s['peak_offset_arcsec']) for s in primary))
    for rad in ('4','6','8'):
        group = [r for r in read('ross') if r['r_px'] == rad]
        scores = sorted(((float(r['scaled']),r['plate']) for r in group), reverse=True)
        assert len(scores) == 49 and scores[0][1] == 'rl03896'
        print(rad, 'pixels, highest two scores', scores[:2])


if __name__ == '__main__':
    main()
