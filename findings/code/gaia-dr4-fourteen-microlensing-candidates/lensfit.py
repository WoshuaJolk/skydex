"""The lens curve and the robust straight fit used by the other scripts. Fit columns in candidates.csv: one lens, Gould (2004) geocentric parameters, reference date fit_ref_mjd; fit_piE_* = 0 where the Earth's motion is not used."""
import numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric_posvel
from astropy.utils import iers
iers.conf.auto_download = False; np.seterr(all='ignore')
day = np.arange(56000., 62001.); T = Time(day, format='mjd', scale='tdb')
(ep, ev), (sp, sv) = [get_body_barycentric_posvel(b, T) for b in ('earth', 'sun')]
POS = (ep - sp).xyz.to_value('au').T*1.01; VEL = (ev - sv).xyz.to_value('au/day').T*1.01      # 1.01: Gaia is slightly further out than the Earth
at = lambda A, t: np.stack([np.interp(t, day, A[:, k]) for k in range(3)], -1)
def rise(u2): u2 = np.maximum(u2, 1e-8); return (u2 + 2)/np.sqrt(u2*(u2 + 4)) - 1
def lens(r, t, late=0., year=1.):
    """extra light of the fitted lens at times t, in units of the lensed light. late (days) and year (1 = 365.25 days) give the Earth a wrong season or a wrong year, for check_season.py"""
    a, d = np.radians([r.ra, r.dec]); E = np.array([-np.sin(a), np.cos(a), 0]); N = np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)])
    m = r.fit_ref_mjd; w = m + (t - m)/year + late; p = at(POS, w) - at(POS, m + late) - np.outer(t - m, at(VEL, m + late)/year); n, e = -(p @ N), -(p @ E)
    return rise(((t - r.fit_t0_mjd)/r.fit_tE_days + r.fit_piE_N*n + r.fit_piE_E*e)**2 + (r.fit_u0 + r.fit_piE_N*e - r.fit_piE_E*n)**2)
def robust(z): return 18*(np.sqrt(1 + (z/3)**2) - 1).sum()
def level(X, f, e, cap=None):
    """robust linear fit f = X c; with cap, height c[0] <= cap x quiet level c[1] (a lens cannot magnify more light than there is)"""
    w = 1/e**2
    for _ in range(30):
        M = (X*w[:, None]).T @ X; c = np.linalg.solve(M, (X*w[:, None]).T @ f)
        if cap and c[0] > cap*c[1]: g = cap*X[:, 0] + X[:, 1]; b = (w*g*f).sum()/(w*g*g).sum(); c = np.array([cap*b, b])
        z = (f - X @ c)/e; w = 1/e**2/np.sqrt(1 + (z/3)**2)
    return c, z, np.linalg.inv(M)
