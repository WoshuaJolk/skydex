"""Period of the star left over from the second search, Gaia DR4 3722151325959203456, from leftover_star_ztf.csv.
Slow drift removed with a 30-day running median; sine fits from 1 to 40 cycles per day; false alarms from shuffled magnitudes.
Run: uv run --with numpy python period.py   (two to three minutes)"""
import csv
import numpy as np

rows = list(csv.DictReader(open('leftover_star_ztf.csv')))
data = {}
for band in 'gri':
    a = np.array([(float(r['mjd']), float(r['mag']), float(r['mag_err'])) for r in rows if r['filter'] == band])
    slow = np.array([np.median(a[abs(a[:, 0] - t) < 15, 1]) for t in a[:, 0]])
    y = a[:, 1] - slow
    keep = abs(y - np.median(y)) < 5 * 1.4826 * np.median(abs(y - np.median(y)))
    data[band] = a[keep, 0], y[keep] - y[keep].mean(), np.full(keep.sum(), y[keep].std())


def power(t, y, e, freq):
    """Chi-square removed by a sine at each frequency."""
    out = np.zeros(len(freq))
    for i in range(0, len(freq), 2000):
        p = 2 * np.pi * np.outer(freq[i:i + 2000], t - 58800)
        c, s, r = np.cos(p) / e, np.sin(p) / e, y / e
        cc, ss, cs, rc, rs = (c * c).sum(1), (s * s).sum(1), (c * s).sum(1), c @ r, s @ r
        out[i:i + 2000] = (rc**2 * ss - 2 * rc * rs * cs + rs**2 * cc) / (cc * ss - cs**2)
    return out


freq = np.arange(1, 40, 5e-5)
total = sum(power(*data[b], freq) for b in 'gri')
best = freq[total.argmax()]
print(f'best frequency {best:.4f} per day = {24 / best:.4f} h, power {total.max():.1f}')
rng = np.random.default_rng(1)
coarse = np.arange(1, 40, 2e-4)
fake = [max(sum(power(data[b][0], rng.permutation(data[b][1]), data[b][2], coarse) for b in 'gri')) for _ in range(5)]
print(f'highest power in 5 shuffled copies {max(fake):.1f}')
for b in 'gri':
    t, y, e = data[b]
    p = 2 * np.pi * best * (t - 58800)
    X = np.c_[np.cos(p), np.sin(p), np.ones(len(t))]
    q = np.linalg.lstsq(X, y, rcond=None)[0]
    print(f'{b}: {len(t)} points, half-range {np.hypot(q[0], q[1]):.4f} +- {y.std() * (2 / len(t))**.5:.4f} mag')
