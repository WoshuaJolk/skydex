"""Shared by check_numbers.py and make_figure.py: reads the tables and measures the share of strongly varying stars."""
import numpy as np, pandas as pd

NORMAL, MASSIVE = (0.55, 0.65), (0.70, 0.95)      # solar masses
T_LOW, T_HIGH, STEP = 10000, 13200, 400           # temperature range (K) and bin
METHODS = {'method 1': ('excess1', 'score1', 3.0), 'method 2': ('excess2', 'score2', 2.5), 'method 3': ('excess3', None, None)}


def read():
    parts = [f'strip_stars_{i}.csv' for i in (1, 2)] + [f'comparison_stars_{i}.csv' for i in (1, 2, 3)]
    return pd.concat([pd.read_csv(p) for p in parts], ignore_index=True)


def measured(d, method, limit=12):
    """the stars that this method measured, with 'strong' = varies by at least `limit` mmag rms"""
    excess, score, least = METHODS[method]
    d = d[d[excess].notna()].copy()
    d['excess'] = d[excess]
    d['strong'] = (d[excess] >= limit) & ((d[score] > least) if score else True)
    return d


def group(d, masses, mass='mass'):
    return d[(d[mass] >= masses[0]) & (d[mass] < masses[1])]


def outside(d, teff='teff', side='both'):
    """comparison stars: too cool or too hot to pulsate"""
    cool, hot = d[teff].between(7500, 9600), d[teff].between(13800, 20000)
    return d[cool if side == 'cool' else hot if side == 'hot' else cool | hot]


def by_temperature(d, high=T_HIGH, teff='teff'):
    """number of stars and of strong ones in each temperature bin"""
    edges = np.arange(T_LOW, high + 1, STEP)
    x = d[(d[teff] >= T_LOW) & (d[teff] < high)]
    n = np.histogram(x[teff], edges)[0]
    return n, np.histogram(x[teff][x.strong], edges)[0]


def average_share(d, **kw):
    """share of strong stars, averaged over the temperature bins, so that each bin counts the same"""
    n, k = by_temperature(d, **kw)
    return np.mean(k / np.maximum(n, 1))


def compare(d, mass='mass', high=T_HIGH, teff='teff', draws=1000, seed=1, side='both'):
    """normal and massive stars: raw share, share outside the strip, corrected share, ratio and its 95% and 68% ranges (bootstrap over stars)"""
    rng, out = np.random.default_rng(seed), []
    for m in (NORMAL, MASSIVE):
        g = group(d, m, mass); o = outside(g, teff, side); s = g[(g[teff] >= T_LOW) & (g[teff] < high)]
        nb = (high - T_LOW) // STEP; b = ((s[teff].values - T_LOW) // STEP).astype(int); y = s.strong.values.astype(float); rate = o.strong.mean(); boot = []
        for _ in range(draws):
            j = rng.integers(0, len(s), len(s))
            boot.append(np.mean(np.bincount(b[j], y[j], nb) / np.maximum(np.bincount(b[j], minlength=nb), 1)) - rng.binomial(len(o), rate) / len(o))
        raw = average_share(g, high=high, teff=teff)
        out.append(dict(stars=len(s), strong=int(y.sum()), raw=raw, outside=rate, share=raw - rate, boot=np.array(boot), err=np.std(boot)))
    a, m = out
    return dict(normal=a, massive=m, raw_ratio=m['raw'] / a['raw'], ratio=m['share'] / a['share'], range95=np.percentile(m['boot'] / a['boot'], [2.5, 97.5]), range68=np.percentile(m['boot'] / a['boot'], [16, 84]))
