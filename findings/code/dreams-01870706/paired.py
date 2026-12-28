"""Compare the two extractions on the same exposures at the published frequency."""
from pathlib import Path
import csv
import numpy as np

ROOT = Path(__file__).resolve().parent
FREQ = 233.6729624
PERIOD = 86400 / FREQ


def fit_by_night(t, y, e, night, draws, harmonics=1):
    """Project out each night's weighted mean in both response and design."""
    angle = 2 * np.pi * FREQ * t
    x = np.column_stack([fn(h * angle) for h in range(1, harmonics + 1)
                         for fn in (np.cos, np.sin)])
    grams, rhs = [], []
    for day in np.unique(night):
        mask = night == day
        w = e[mask] ** -2
        a = x[mask] - np.average(x[mask], axis=0, weights=w)
        b = y[mask] - np.average(y[mask], weights=w)
        grams.append((a.T * w) @ a)
        rhs.append((a.T * w) @ b)
    lhs = np.einsum('ij,jkl->ikl', draws, grams)
    return np.linalg.solve(lhs, (draws @ rhs)[..., None])[..., 0]


def compare(band):
    data = [np.loadtxt(ROOT / f'{sid}_{band}.csv', delimiter=',', skiprows=1)
            for sid in ('1217', '11257')]
    first, second = [a[a[:, 1].argsort()] for a in data]
    np.testing.assert_allclose(first[:, :2], second[:, :2], atol=1e-7, rtol=0)
    nights = np.floor(first[:, 1]).astype(int)
    n = len(np.unique(nights))
    # Use identical draws for both positions to preserve shared exposure noise.
    rng = np.random.default_rng(20261227)
    draws = np.vstack([np.ones(n), rng.multinomial(n, np.full(n, 1 / n), 20000)])
    a, b = [fit_by_night(d[:, 0], d[:, 2], d[:, 3], nights, draws)
            for d in (first, second)]
    ca, cb = [v[:, 0] + 1j * v[:, 1] for v in (a, b)]
    delay = np.angle(cb / ca) * PERIOD / (2 * np.pi)
    ratio = np.abs(cb / ca)
    for key, values in [('peak_B_minus_A_s', delay), ('count_ratio_B_over_A', ratio)]:
        lo, hi = np.percentile(values[1:], [2.5, 97.5])
        print(band, len(first), n, key, 'estimate, 95% interval', values[0], lo, hi)

    # Check how far the waveform at 1217 departs from a sinusoid.
    v = fit_by_night(first[:, 0], first[:, 2], first[:, 3], nights, draws, 2)
    rel = np.linalg.norm(v[:, 2:], axis=1) / np.linalg.norm(v[:, :2], axis=1)
    # Find global extrema on a grid, then interpolate locally with a parabola.
    x = np.arange(512) * (2*np.pi / 512)
    basis = np.array([np.cos(x), np.sin(x), np.cos(2*x), np.sin(2*x)])
    curves = sum(c[:, None] * h for c, h in zip(v.T, basis))
    def phase(idx):
        rows = np.arange(len(v))
        left = curves[rows, idx - 1]
        mid = curves[rows, idx]
        right = curves[rows, (idx + 1) % len(x)]
        return (idx + 0.5*(left-right)/(left-2*mid+right)) / len(x)
    rise = (phase(curves.argmax(axis=1)) - phase(curves.argmin(axis=1))) % 1
    print(band, '1217 amplitude 2f / f', rel[0], 'rise fraction', rise[0],
          '95% interval', np.percentile(rise[1:], [2.5, 97.5]))


if __name__ == '__main__':
    for band in 'rz':
        compare(band)
    with (ROOT / '1217_match_audit.tsv').open() as f:
        nearby = [r for r in csv.DictReader(f, delimiter='\t') if float(r['sep_tile_arcsec']) < .3]
    print('Within 0.3 arcsec', [(r['catalog'], r['source_id']) for r in nearby])
    ra, dec = np.radians([[float(r[k]) for r in nearby if r['catalog'] == 'DR4']
                          for k in ('ra', 'dec')])
    h = np.sin(np.diff(dec)/2)**2 + np.prod(np.cos(dec))*np.sin(np.diff(ra)/2)**2
    print('DR4 separation in arcsec', 7200*np.degrees(np.arcsin(np.sqrt(h)))[0])
