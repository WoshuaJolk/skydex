"""Depth of the dips in a second survey, at the times that TESS alone predicts. Needs numpy. Run it to print the table."""
import csv, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def clock(star):
    """Period and time of the dips from the TESS dip times of dips.csv (straight line, weighted)."""
    q = [r for r in table("dips.csv") if r["star"] == star and float(r["depth_ppm"]) > 2.8 * float(r["depth_error"])]
    n, t = np.array([float(r["dip_number"]) for r in q]), np.array([float(r["dip_time_btjd"]) for r in q]); w = 1440 / np.hypot([float(r["time_error_min"]) for r in q], 1)
    a, b = np.linalg.lstsq(np.c_[np.ones(len(n)), n] * w[:, None], t * w, rcond=None)[0]
    return b, a


def tess(star, year):
    """Depth (percent) and length (h) of the TESS dips in that year; before the first and after the last season the nearest one."""
    q = [[float(r[k]) for k in ("year", "depth_ppm", "length_h")] for r in table("dips.csv") if r["star"] == star]; y, d, l = np.array(q).T
    return np.interp(year, y, d) / 1e4, np.interp(year, y, l)


def hours(t, star):
    p, t0 = clock(star); return ((t - t0 + p / 2) % p - p / 2) * 24


def shape(h, length):
    return np.clip((length / 2 - abs(h)) / (.3 * length), 0, 1)


def fit(h, y, e, group, length):
    """Weighted least squares: one level per group and one dip of the TESS length; returns the depth and its formal error."""
    A = np.zeros((len(h), group.max() + 2)); A[np.arange(len(h)), group] = 1; A[:, -1] = -shape(h, length); w = 1 / e ** 2
    C = np.linalg.pinv((A * w[:, None]).T @ A); return (C @ ((A * w[:, None]).T @ y))[-1], C[-1, -1] ** .5


def atlas(star, first, last, band="o", spread=.8, resamples=1000, late=0.):
    """Depth in the ATLAS images of the years first <= year < last; the error comes from drawing whole nights at random."""
    q = [r for r in table(f"atlas_{star.lower().replace('-', '')}.csv") if r["filter"] in band]; t = np.array([float(r["btjd"]) for r in q]); f = np.array([float(r["light"]) for r in q])
    e = np.hypot(100 * np.array([float(r["error_of_field_stars"]) for r in q]), spread); year = 2000 + (t + 5455) / 365.25; h = hours(t, star); key = np.array([r["image"][:3] + r["filter"] + str(int(y)) for r, y in zip(q, year)]); y = np.full(len(f), np.nan)
    for k in set(key):
        s = key == k; out = s & (abs(h) > 1.6)
        if out.sum() >= 6:
            y[s] = 100 * f[s] / np.median(f[out])
    sd = 1.4826 * np.nanmedian(abs(y[abs(h) > 1.6] - 100)); s = np.isfinite(y) & (abs(y - 100) < 6 * sd + 3) & (year >= first) & (year < last); length = max(tess(star, year[s].mean())[1], 1.5)
    h, y, e, night, year = h[s] - late, y[s], e[s], np.floor(t[s] + .5), year[s]; group = np.unique(key[s], return_inverse=True)[1]; d, _ = fit(h, y, e, group, length); rng = np.random.default_rng(1)
    parts = [np.where(night == n)[0] for n in np.unique(night)]; draws = []
    for _ in range(resamples):
        j = np.concatenate([parts[k] for k in rng.integers(0, len(parts), len(parts))]); draws.append(fit(h[j], y[j], e[j], group[j], length)[0])
    inside = shape(h, length) > .5
    return dict(depth=d, error=np.std(draws), images=int(inside.sum()), nights=len(set(night[inside])), year=year[inside].mean(), tess=tess(star, year[inside].mean())[0], h=h, light=y, n=len(h))


def gaia(star, band="g", length=None):
    """Depth in Gaia DR4 epoch photometry (one level for all years); chance = share of random draws that are as deep."""
    q = [r for r in table("gaia_photometry.csv") if r["star"] == star and r["band"] == band]; t, f, e = (np.array([float(r[k]) for r in q]) for k in ("btjd", "light_percent", "error_percent")); sd = 1.4826 * np.median(abs(f - 100))
    e = np.hypot(e, max(sd ** 2 - np.median(e) ** 2, .03 ** 2) ** .5); s = abs(f - 100) < 6 * np.maximum(e, sd); h, f, e, t = hours(t, star)[s], f[s], e[s], t[s]
    d, u = fit(h, f, e, np.zeros(len(h), int), length); i = shape(h, length) > .4; w = 1 / e ** 2; low = lambda k: np.average(f, weights=w) - np.average(f[k], weights=w[k]); rng = np.random.default_rng(1)
    return dict(depth=d, error=u, points=int(i.sum()), years=2000 + (t[i] + 5455) / 365.25, chance=np.mean([low(rng.permutation(len(f))[:i.sum()]) >= low(i) for _ in range(5000)]), spread=sd)


if __name__ == "__main__":
    for a, b in ((2016, 2022), (2022, 2024), (2024, 2027), (2016, 2020), (2020, 2022), (2022, 2023), (2023, 2024), (2024, 2025), (2025, 2027)):
        r = atlas("TOI-3908", a, b); print(f"ATLAS {a}-{b - 1}: {r['depth']:.2f} +- {r['error']:.2f} percent ({r['images']} images in the dips, {r['nights']} nights, mean year {r['year']:.1f}); TESS {r['tess']:.2f}")
    r = gaia("TOI-3908", "g", 1.5); print(f"Gaia G: {r['depth']:.2f} +- {r['error']:.2f} percent, {r['points']} points in the dips ({np.round(r['years'], 1)})")
