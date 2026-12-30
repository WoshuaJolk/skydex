"""How fast should the star have moved when ESO looked? Four answers from Gaia's 42 speeds (the page's gaia_epoch_rv.csv). Needs numpy, astropy."""
import csv, os, numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as u
from astropy.utils import iers; iers.conf.auto_download = False
HERE = os.path.dirname(os.path.abspath(__file__)); GAIA = os.path.join(HERE, *['..'] * 4, 'code', 'asas-j091029-4855-single-lined-dark-companion', 'gaia_epoch_rv.csv')
r = [x for x in csv.DictReader(open(GAIA)) if x['valid'] == '1']; t, v, e = (np.array([float(x[k]) for x in r]) for k in ('obs_time_bjd_tcb', 'rv_kms', 'rv_err_kms'))
T0, P0, EXTRA = 2457849.40384523, .3383382, 23.4      # the page's clock; extra scatter that makes the circle fit (km/s)
star = SkyCoord(137.61935 * u.deg, -48.92356 * u.deg); vlt = EarthLocation.from_geodetic(-70.4045, -24.6272, 2648); eso = []
for start in (60413.09714269, 60413.10069738):        # MJD, 220 seconds each
    x = Time(start + 110 / 86400, format='mjd', scale='utc', location=vlt); eso.append((x.tcb + x.light_travel_time(star)).jd)
eso = np.array(eso); print('middle of the two series, BJD (TCB):', *('%.5f' % x for x in eso))
def circle(P, t, v, e):
    q = 2 * np.pi * (t - T0) / P; X = np.column_stack([np.ones_like(q), np.cos(q), np.sin(q)]); w = 1 / np.hypot(e, EXTRA); k = np.linalg.lstsq(X * w[:, None], v * w, rcond=None)[0]; return k, (((v - X @ k) * w) ** 2).sum()
def at(k, P, x): q = 2 * np.pi * (x - T0) / P; return k[0] + k[1] * np.cos(q) + k[2] * np.sin(q)
def period(t, v, e):
    G = np.linspace(P0 - 6e-6, P0 + 6e-6, 601); G = np.linspace(*(G[np.argmin([circle(p, t, v, e)[1] for p in G])] + np.array([-2e-8, 2e-8])), 41); return G[np.argmin([circle(p, t, v, e)[1] for p in G])]
k, _ = circle(P0, t, v, e); print('swing %.1f, middle speed %.1f, speeds ahead of the light clock by %.4f of a turn' % (np.hypot(k[1], k[2]), k[0], np.arctan2(-k[1], -k[2]) / 2 / np.pi))
page = lambda shift: -24.7 - 215.7 * np.sin(2 * np.pi * ((eso - T0) / P0 + shift))
print('A  fixed before the look (light clock, TESS shift 0.0275):       %.0f and %.0f' % tuple(page(.0275)))
print('B  A with the 0.019 by which the speeds run ahead (page\'s log):  %.0f and %.0f' % tuple(page(.0275 + .019)))
rng = np.random.default_rng(1); b, c, d = [], [], []
for n in range(1000):
    i = rng.integers(0, len(t), len(t)); kk, _ = circle(P0, t[i], v[i], e[i]); b.append(at(kk, P0, eso + (.0275 + rng.normal(0, .007)) * P0)); d.append(at(kk, P0, eso))
    if n < 300: p = period(t[i], v[i], e[i]); c.append(at(circle(p, t[i], v[i], e[i])[0], p, eso))
print('B  the same from our own fit of the 42 speeds:                    %.0f and %.0f, error %.0f' % (*at(k, P0, eso + .0275 * P0), np.std(b)))
p = period(t, v, e); print('C  speeds alone, period free (%.7f days), no light clock:   %.0f and %.0f, error %.0f' % (p, *at(circle(p, t, v, e)[0], p, eso), np.std(c, axis=0).mean()))
print('D  only spots moved the dimmest moments, so no TESS shift:       %.0f and %.0f, error %.0f' % (*at(k, P0, eso), np.std(d, axis=0).mean()))
line = np.polyfit([0, 2055, 4234, 6399, 8562], [0, -.011, -.022, -.027, -.028], 1)[0]; print('period if the dimmest moments (page\'s logs/odd_ephem.log) follow the orbit: %.7f days' % (P0 * (1 + line)))
