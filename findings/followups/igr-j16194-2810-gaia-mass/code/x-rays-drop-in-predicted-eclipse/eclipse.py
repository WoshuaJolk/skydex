"""Window statistics. A light curve is t, s, e, v: time, signal, exposure (or weight), variance of the signal; flux = sum(s)/sum(e)."""
import numpy as np
P, T0, HALF = 192.588, 59748.7, 8.35        # Mathur 2026, version 2: orbit (d), mid-eclipse (MJD), half the predicted 16.7 d
BIN = HALF / 8                              # bins of the tables (1.04 d), aligned with the window edges
def binned(t):
    """bin number and bin middle; the bins restart in every orbit, so that the window edges are bin edges"""
    c = np.round((t - T0) / P); j = np.floor((t - T0 - c * P + HALF) / BIN); return c * 1000 + j, T0 + c * P - HALF + (j + .5) * BIN
def centres(t, p=P, t0=T0): return t0 + p * np.arange(np.floor((t.min() - HALF - t0) / p), np.ceil((t.max() + HALF - t0) / p) + 1)
def ratio(t, s, e, v, p=P, t0=T0, lo=-HALF, hi=HALF, seed=1):
    ph = (t - t0 + p / 2) % p - p / 2; i = (ph >= lo) & (ph < hi); o = np.abs(ph) >= HALF
    a, b = s[i].sum() / e[i].sum(), s[o].sum() / e[o].sum(); ea, eb = v[i].sum() ** .5 / e[i].sum(), v[o].sum() ** .5 / e[o].sum()
    c = np.round((t[i] - t0) / p).astype(int); u, c = np.unique(c, return_inverse=True); S, E = np.bincount(c, s[i]), np.bincount(c, e[i])
    k = np.random.default_rng(seed).integers(0, len(u), (10000, len(u))); z = S[k].sum(1) / E[k].sum(1)
    return {'R': a / b, 'eR': np.hypot(ea / b, a / b * eb / b), 'in': a, 'ein': ea, 'out': b, 'eout': eb, 'cycles': len(u), 'boot': z.std() / b}
def shifted(t, s, e, n, p=P, t0=T0, seed=2):
    """n sets of windows, the window of every cycle moved at random by itself; returns the ratios and how many are as low as the real one"""
    o = np.argsort(t); t = t[o]; cs, ce = np.r_[0, np.cumsum(s[o])], np.r_[0, np.cumsum(e[o])]; c = centres(t, p, t0); g = np.random.default_rng(seed)
    def f(m):
        i, j = np.searchsorted(t, m - HALF), np.searchsorted(t, m + HALF); a, b = (cs[j] - cs[i]).sum(-1), (ce[j] - ce[i]).sum(-1)
        return (a / b) / ((cs[-1] - a) / (ce[-1] - b))
    real = f(c); R = np.concatenate([f(c + p * (g.random((m, len(c))) - .5)) for m in [20000] * (n // 20000) + ([n % 20000] if n % 20000 else [])])
    return R, int((R <= real).sum())
