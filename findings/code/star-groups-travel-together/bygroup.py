"""The rule. One speed for a group's stars, own spread up to 3 km/s; stated errors widened as the practice clusters show."""
import numpy as np
MU = np.arange(-6, 6.01, .5); SP = np.array([.3, .7, 1.2, 1.8, 2.5, 3.5, 5, 7, 10, 14, 20, 30.]); FR = np.arange(.05, 1.0, .05); LOW, WIDE = .35, 3.
def widen(e, color):
    """factor for the stated error: grows with the error, and for very blue and very red stars"""
    k = np.interp(e, [1.25, 1.75, 2.25, 2.75, 3.25, 3.75], [1, 1.02, 1.08, 1.12, 1.15, 1.22]); return e * k * np.where((color < .4) | (color > 1.5), 1.25, 1.)
def weigh(d, e):
    """how sure is it that at least about a third (0.35) of the stars share one speed with an own spread up to 3 km/s; best share; best own spread"""
    n1 = lambda x, s: np.exp(-.5 * (x / s) ** 2) / s / 2.506628; d = d - np.median(d); B = .5 * n1(d, np.hypot(8, e)) + .5 * n1(d, np.hypot(35, e)); N = n1(d - MU[:, None, None], np.hypot(SP[:, None], e))
    L = np.stack([np.log(f * N + (1 - f) * B).sum(-1) for f in FR], -1); W = np.gradient(np.log(SP))[None, :, None]; P = np.exp(L - L.max()) * W; P /= P.sum(); a, b, c = np.unravel_index(P.argmax(), P.shape); return P[:, SP <= WIDE][:, :, FR >= LOW - 1e-9].sum(), FR[c], SP[b]
def name(p): return 'together' if p >= .8 else 'apart' if p <= .05 else 'open'
