"""The rules (RULES.md) as a program: from the objects on the tracks to the time of a photograph and to the sightings"""
import numpy as np
HALF, EDGE = 1.0, 1.5                                                                # arcsec across; minutes beyond the ends of the exposure
SIDE = (-10., -7., 7., 10.)                                                          # control tracks beside the right one, arcsec
FEW, LATE, GOOD = 8, 5., 5.                                                          # objects needed for a time; whole trails: minutes from the middle; largest error of the middle, minutes


def right_brightness(m, V, usual):
    """archive's magnitude minus computed V, compared with what is usual for the survey; the trails of bright asteroids are overexposed"""
    d = m - V - usual; return np.where(V < 17, d < 2, (d > -.7) & (d < .6))


def elongation(length, first_palomar):
    """1 - b/a of a whole trail: an even line, length in arcsec, blurred by 1.0 arcsec (rms), 1.4 in the first Palomar survey"""
    return 1 - 1 / np.sqrt(1 + (length / np.where(first_palomar, 1.4, 1.)) ** 2 / 12)


_G = np.arange(-130, 130.1, .5); _I, _J = np.triu_indices(len(_G), 8); _MID, _LEN = (_G[_I] + _G[_J]) / 2, _G[_J] - _G[_I]; _K = np.rint((_MID - _MID.min()) * 4).astype(int); _M = _MID.min() + np.arange(_K.max() + 1) / 4


def middle(t, across, fits, speed, ident, exp, listed):
    """The time of one photograph from the objects around its asteroids: t minutes after the assumed middle, across arcsec beside the track, fits: right brightness?, speed arcsec per minute, ident: which asteroid,
    exp: length of the exposure in the list, listed: can that be trusted?
    Every pair of a first and a last minute is tried. The pieces of broken trails lie evenly between them; objects that are alone on their track gather in the middle. Returns middle, error (68 %), time between
    the first and the last piece, its error, objects within the exposure; None if there are too few"""
    beside = max(((abs(across) > 4.5) & (abs(across) < 10.5)).sum() / 6, .5) / (exp + 4 * 14); on = abs(across) < HALF
    if on.sum() < FEW: return None
    t, fits, speed, ident = t[on], fits[on], speed[on], ident[on]; _, w, c = np.unique(ident, return_inverse=True, return_counts=True); one = (c[w] == 1) & fits
    x = np.sort(t[~one]); n = np.searchsorted(x, _G); n = n[_J] - n[_I]; rate = np.maximum(n / _LEN, beside); L = np.where(n > 0, n * np.log(rate / beside), 0) - (rate - beside) * _LEN
    L = L + np.log(.8 * np.exp(-.5 * ((_LEN - exp + 4) / 4) ** 2) / 10 + .001 if listed else .005)
    if one.any():
        g = t[one][:, None] - _M; even = (abs(g) < exp / 2) / exp; Q = []
        for s0 in (1., 2., 3.5):
            s = np.hypot(s0, .35 / speed[one])[:, None]; peak = np.exp(-.5 * (g / s) ** 2) / (s * 2.507); Q += [np.log(p * peak + (1 - p) * even + beside / 20).sum(0) for p in (.02, .25, .5, .75, .95)]
        L = L + np.max(Q, 0)[_K]
    w = np.exp(L - L.max()); w /= w.sum(); m, l = (w * _MID).sum(), (w * _LEN).sum(); inside = int((abs(t - m) < max(exp, l) / 2).sum())
    if inside < FEW or inside < 3 * beside * exp: return None
    return m, np.hypot(1.3 * np.sqrt((w * (_MID - m) ** 2).sum()), .3), l, np.sqrt((w * (_LEN - l) ** 2).sum()), inside


def interrupted(t, ident, length):
    """was the shutter closed for a while? The longest time without a piece of a broken trail, if it is longer than 4 minutes and not by chance (1 in 1000)"""
    _, w, c = np.unique(ident, return_inverse=True, return_counts=True); x = np.sort(t[(c[w] > 1) & (abs(t) < length / 2)])
    if len(x) < 25: return None
    g = np.diff(x); j = g.argmax(); return (x[j], x[j + 1]) if g[j] > 4 and len(x) * np.exp(-len(x) * g[j] / length) < 1e-3 else None


def sightings(H, n, exp, side=0.):
    """per pair (n pairs): number of objects on the track moved sideways by side arcsec, and the brightest of them"""
    k = np.where((abs(H["ac"] - side) < HALF) & (abs(H["t"]) < exp[H["plate"]] / 2 + EDGE))[0]; i = H["id"][k]; count = np.bincount(i, minlength=n); m = np.where(np.isfinite(H["m"][k]), H["m"][k], 99); s = np.lexsort((m, i)); u, f = np.unique(i[s], return_index=True)
    best = np.full(n, -1); best[u] = k[s][f]; return count, best
