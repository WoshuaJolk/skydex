"""Finds and tests the period of AT 2026acwm. Reads alerts.csv and catalogue.csv, writes numbers.json.

    uv run --with numpy,astropy python period.py          (two kinds of 100 shuffles for each of 8 data sets: about 15 minutes;
                                                          'period.py 5' gives a quick look)

Model: a wave plus its half-period wave, one amplitude for all bands. Before the fit each band is set to zero in each
calendar month (median), so slow changes and colours drop out; a band needs 3 points in a month. Search: 8 to 36 cycles a day.
'power' = share of the (weighted) scatter that the model removes."""
import csv, json, sys
import numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as u
from astropy.utils import iers
iers.conf.auto_download = False
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
RA, DEC = 326.82834, -13.47469
rng = np.random.default_rng(20261228)
out = {}


def load(name):
    r = list(csv.reader(open(name)))[1:]
    return np.array([float(x[0]) for x in r]), np.array([x[1] for x in r]), np.array([float(x[2]) for x in r]), np.array([float(x[3]) for x in r])


def day(mjd): return np.datetime64('1858-11-17') + np.floor(mjd).astype('timedelta64[D]')


def years_months(mjd):
    d = day(mjd)
    return d.astype('datetime64[Y]').astype(int) + 1970, d.astype('datetime64[M]').astype(int)


def level(band, month, mag, least=3):
    """difference from the month's median in the same band; not a number where a month has too few points"""
    y = np.full(len(mag), np.nan)
    for k in set(zip(band, month)):
        i = (band == k[0]) & (month == k[1])
        if i.sum() >= least: y[i] = mag[i] - np.median(mag[i])
    return y


def scan(t, y, w, over=4, lo=8., hi=36.):
    """power at every trial frequency; times rounded to 2 minutes, sums by one fast Fourier transform"""
    n = int(over * (np.ptp(t) + 1) * 720); n = min(2**i * m for i in range(8, 27) for m in (1, 3, 5, 9, 15) if 2**i * m >= n)     # a length that transforms fast
    j = np.round((t - t.min()) * 720).astype(int)
    a = np.fft.rfft(np.bincount(j, w, n)); b = np.fft.rfft(np.bincount(j, w * (y - np.average(y, weights=w)), n))
    k = np.arange(int(lo * n / 720) + 1, int(hi * n / 720)); W = {q: np.conj(a[q * k]) for q in (1, 2, 3, 4)}; W[0] = np.full(len(k), w.sum() + 0j)
    M = np.empty((len(k), 5, 5)); R = np.zeros((len(k), 5)); M[:, 0, 0] = w.sum()
    for p in (1, 2):
        M[:, 0, 2*p-1] = M[:, 2*p-1, 0] = W[p].real; M[:, 0, 2*p] = M[:, 2*p, 0] = W[p].imag
        z = np.conj(b[p * k]); R[:, 2*p-1] = z.real; R[:, 2*p] = z.imag
        for q in (1, 2):
            s = W[p + q]; d = W[abs(p - q)]; g = np.sign(p - q)
            M[:, 2*p-1, 2*q-1] = (d.real + s.real) / 2; M[:, 2*p, 2*q] = (d.real - s.real) / 2
            M[:, 2*p, 2*q-1] = (s.imag + g * d.imag) / 2; M[:, 2*q-1, 2*p] = M[:, 2*p, 2*q-1]
    x = np.linalg.solve(M, R[..., None])[..., 0]
    return k * 720 / n, (x * R).sum(1) / (w * (y - np.average(y, weights=w))**2).sum()


T0 = 60000.


def design(f, t):
    p = 2 * np.pi * f * (t - T0)
    return np.stack([np.ones_like(p), np.cos(p), np.sin(p), np.cos(2*p), np.sin(2*p)], 1)


def fit(f, t, y, w):
    A = design(f, t); s = np.sqrt(w); c = np.linalg.lstsq(A * s[:, None], y * s, rcond=None)[0]
    return 1 - (w * (y - A @ c)**2).sum() / (w * (y - np.average(y, weights=w))**2).sum(), c


def refine(f, t, y, w, half=4e-4, step=4e-6):
    g = np.arange(f - half, f + half, step); p = [fit(x, t, y, w)[0] for x in g]
    return float(g[int(np.argmax(p))])


def top(t, y, w, center=None, width=.02, tries=8):
    """best frequency and its power: the highest peaks of the scan, each measured again without rounding on a finer grid.
    The same steps are used for the star and for every shuffled copy. center: look only within width of this frequency"""
    f, p = scan(t, y, w); k = np.flatnonzero((p[1:-1] >= p[:-2]) & (p[1:-1] >= p[2:])) + 1
    if center is not None: k = k[abs(f[k] - center) < max(width, 2 * (f[1] - f[0]))]
    b = (0., 0.)
    for q in k[np.argsort(-p[k])[:tries]]:
        for g in f[q] + (f[1] - f[0]) * np.linspace(-1, 1, 11): b = max(b, (float(fit(g, t, y, w)[0]), float(g)))
    return b[1], b[0]


mjd, band, mag, err = load('alerts.csv')
tm = Time(mjd + 15 / 86400, format='mjd', scale='utc', location=EarthLocation.from_geodetic(-116.8650, 33.3564, 1712))     # middle of the 30 s exposure
bjd = (tm.tdb + tm.light_travel_time(SkyCoord(RA, DEC, unit='deg'))).mjd
year, month = years_months(mjd); y = level(band, month, mag); ok = np.isfinite(y); w = 1 / (err**2 + .15**2); night = np.floor(mjd).astype(int)
out['alerts'] = dict(exposures=len(mjd), nights=len(set(night)), used=int(ok.sum()), nights_used=len(set(night[ok])), by_band={b: int(((band == b) & ok).sum()) for b in 'gri'},
                     first=str(day(mjd.min())), last=str(day(mjd.max())))
sets = {'all': ok}; sets.update({str(q): ok & (year == q) for q in (2020, 2023, 2024, 2026)}); sets.update({b: ok & (band == b) for b in 'gri'})
f0 = None
for name, m in sets.items():
    t, v, e = bjd[m], y[m], w[m]; best = top(t, v, e)[0]; best = refine(best, t, v, e, *((4e-4, 4e-6) if np.ptp(t) > 400 else (.004, 4e-5)))
    if f0 is None: f0 = best
    A, c = fit(best, t, v, e); ph = np.linspace(0, 1, 2000, endpoint=False); curve = design(f0, T0 + ph / f0)[:, 1:] @ fit(f0, t, v, e)[1][1:]
    r = dict(points=int(m.sum()), best_cycles_a_day=round(best, 5), minutes=round(1440 / best, 4), power=round(float(A), 3), one_day_neighbours=[round(top(t, v, e, best + s * 1.0027)[1], 3) for s in (-1, 1)],
             half_period=round(top(t, v, e, 2 * best)[1], 3), range_mag=round(float(np.ptp(curve)), 2), brightest_at_phase=round(float(ph[curve.argmin()]), 2))
    keys = np.array([a + str(b) for a, b in zip(band[m], month[m])]); G = [np.flatnonzero(keys == k) for k in np.unique(keys)]; un, inv = np.unique(night[m], return_inverse=True); s1 = []; s2 = []
    for _ in range(N):
        j = np.arange(len(t))
        for g in G: j[g] = rng.permutation(g)
        s1.append(top(t, v[j], e[j])[1]); s2.append(top(t + rng.uniform(-.0625, .0625, len(un))[inv], v, e)[1])
    r['highest_power_in_shuffles'] = dict(magnitudes_mixed_within_a_month=round(float(max(s1)), 3), nights_moved_by_up_to_90_min=round(float(max(s2)), 3), trials=N)
    out[name] = r; print(name, r, flush=True)
# error of the period: draw the nights again with repetition
t, v, e = bjd[ok], y[ok], w[ok]; un, inv = np.unique(night[ok], return_inverse=True); idx = [np.flatnonzero(inv == k) for k in range(len(un))]; B = []
for _ in range(200):
    j = np.concatenate([idx[k] for k in rng.integers(0, len(un), len(un))]); B.append(refine(f0, t[j], v[j], e[j], 3e-4, 5e-6))
out['period'] = dict(minutes=round(1440 / f0, 5), error=round(1440 / f0**2 * float(np.std(B)), 5), cycles_a_day=round(f0, 6), error_cycles_a_day=round(float(np.std(B)), 6))
# is one cycle really 93 minutes?  power removed by 46.6 min alone, by 93.2 with 46.6, and with waves of 186.5 and 62.2 min added
def waves(ks):
    A = np.stack([np.ones_like(t)] + [g(2 * np.pi * f0 * k * (t - T0)) for k in ks for g in (np.cos, np.sin)], 1); s = np.sqrt(e); c = np.linalg.lstsq(A * s[:, None], v * s, rcond=None)[0]
    return round(float(1 - (e * (v - A @ c)**2).sum() / (e * (v - np.average(v, weights=e))**2).sum()), 3)
out['which_cycle'] = {'46.6 min only': waves([2]), '93.2 and 46.6 min': waves([1, 2]), 'also 186.5 and 62.2 min': waves([.5, 1, 1.5, 2])}
# each season predicted from the other data, with the period found without it
P = {}
for q in (2020, 2023, 2024, 2026):
    a = ok & (year != q); b = ok & (year == q); g = refine(top(bjd[a], y[a], w[a])[0], bjd[a], y[a], w[a]); c = fit(g, bjd[a], y[a], w[a])[1]; m = design(g, bjd[b])[:, 1:] @ c[1:]
    P[q] = dict(period_without_it=round(1440 / g, 4), correlation=round(float(np.corrcoef(m, y[b])[0, 1]), 3), highest_in_2000_shuffles=round(max(float(np.corrcoef(rng.permutation(m), y[b])[0, 1]) for _ in range(2000)), 3))
out['season_predicted_from_the_others'] = P
# catalogue brightness (whole star, not the difference from a comparison image): level by year, and the period again
hm, cb, cm, ce = load('catalogue.csv'); cy, cmo = years_months(hm); L = {}
for q in sorted(set(cy)):
    for b in 'ri':
        i = (cy == q) & (cb == b)
        if i.sum(): L[f'{q} {b}'] = dict(points=int(i.sum()), median=round(float(np.median(cm[i])), 2), brightest=round(float(cm[i].min()), 2), faintest=round(float(cm[i].max()), 2))
out['catalogue_by_year'] = L
q = (cy == 2021) & (cb == 'r'); s = hm < 59260
out['catalogue_2021_r'] = dict(january=dict(points=int((q & s).sum()), median=round(float(np.median(cm[q & s])), 2)), later={str(day(h)): round(float(x), 2) for h, x in zip(hm[q & ~s], cm[q & ~s])})
bright = np.isin(cy, (2020, 2023, 2024)) | ((cy == 2021) & (hm < 59260)); yy = level(cb, cmo, np.where(bright, cm, np.nan)); i = np.isfinite(yy) & bright; cw = 1 / (ce**2 + .15**2)
D = hm[i], yy[i], cw[i]; g = refine(top(*D)[0], *D); out['catalogue_period'] = dict(points=int(i.sum()), minutes=round(1440 / g, 4), power=round(float(fit(g, *D)[0]), 3), half_period=round(top(*D, 2 * g)[1], 3))
L = {}
for q in sorted(set(year)):
    for b in 'gri':
        i = (year == q) & (band == b)
        if i.sum(): L[f'{q} {b}'] = dict(points=int(i.sum()), median=round(float(np.median(mag[i])), 2), first=str(day(mjd[i].min())), last=str(day(mjd[i].max())))
out['alerts_by_year'] = L
json.dump(out, open('numbers.json', 'w'), indent=1); print(json.dumps({k: out[k] for k in ('alerts', 'period', 'which_cycle', 'season_predicted_from_the_others', 'catalogue_period', 'catalogue_by_year', 'alerts_by_year')}, indent=0))
