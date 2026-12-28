"""The search for pile-ups, shared by build.py and check.py."""
import numpy as np
from scipy.stats import poisson
C, F0 = 299792.458, 1420.40575; LO, HI, STEP = 1305.0, 1420.0, 0.05; NB = int(round((HI-LO)/STEP))
def hist(f, w=None): return np.bincount(np.clip(np.floor((np.asarray(f)-LO)/STEP+1e-6).astype(int), 0, NB-1), weights=w, minlength=NB)
track = lambda dec: np.floor((np.asarray(dec)+15)/.361).astype(int)      # scan tracks, 21.65 arcmin apart
edge = lambda mhz: int(round((mhz-LO)/STEP))
def window(h, k, a, b):
    """sum of the frequency bins from a to b MHz around bin edge k"""
    s = np.r_[0, np.cumsum(h)]; i, j = (np.clip(np.asarray(k)+int(round(t/STEP)), 0, NB) for t in (a, b)); return s[j]-s[i]
beside = lambda h, k: window(h, k, -4, -.5)+window(h, k, .5, 4)
def expected(dropped, chance, k, hw=.2):
    """dropped entries expected within hw MHz of edge k: the summed drop chance of all entries there (chance: from a smooth
    model of signal-to-noise ratio, width, flux and frequency), scaled to the number really dropped 0.5 to 4 MHz away"""
    return window(chance, k, -hw, hw)*beside(dropped, k)/np.maximum(beside(chance, k), 1e-9)
def find(dropped, chance, pmax=1e-5, hw=.2):
    k = np.arange(edge(1305.7), edge(1419.3)+1); n = window(dropped, k, -hw, hw); lam = np.maximum(expected(dropped, chance, k, hw), .3); p = poisson.sf(n-1, lam); out = []
    for i in np.argsort(p, kind='stable'):
        if p[i] > pmax: break
        c = LO+STEP*k[i]
        if all(abs(c-o[0]) >= .5 for o in out): out.append((round(c, 2), int(n[i]), float(lam[i]), float(p[i])))
    return sorted(out)
