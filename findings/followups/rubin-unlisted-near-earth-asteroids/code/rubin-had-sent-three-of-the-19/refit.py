"""Fits an orbit to the published dots of each of the 19 asteroids, with a program of our own.

python3 refit.py detections.csv catalog.csv     needs numpy, scipy and astropy, one to two minutes
Both tables: the page's code folder. Writes orbits.csv into the folder where it is started.

Pull of the Sun, Earth, Moon, Venus and Jupiter; light travel time; Rubin's own place on the turning Earth.
Every dot has the same weight. Three fits per asteroid start 0.6, 1 and 1.5 times as far away as the page says;
the best one counts.
"""
import csv, sys, warnings
import numpy as np
from astropy import units as u
from astropy.coordinates import EarthLocation, get_body_barycentric, solar_system_ephemeris
from astropy.time import Time
from astropy.utils import iers
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
warnings.filterwarnings('ignore'); iers.conf.auto_download = False; iers.conf.auto_max_age = None
solar_system_ephemeris.set('builtin')
GM = 0.01720209895 ** 2                                                 # Sun, au^3 per day^2
PULL = {'sun': 1, 'earth': 1 / 332946.05, 'moon': 1 / 27068703, 'venus': 1 / 408523.7, 'jupiter': 1 / 1047.3486}
LIGHT = 173.144632674                                                   # au per day
RUBIN = EarthLocation(lat=-30.244633 * u.deg, lon=-70.749417 * u.deg, height=2663 * u.m)
TILT = np.radians(23.4392911)


def fit(name, dots, page):
    t = Time([float(d['mjd_tai']) for d in dots], format='mjd', scale='tai').tdb
    ra, dec = (np.radians([float(d[k]) for d in dots]) for k in ('ra_deg', 'dec_deg'))
    t0 = t.mjd.mean(); grid = np.arange(t.mjd.min() - .6, t.mjd.max() + .6, .05); gt = Time(grid, format='mjd', scale='tdb')
    body = {b: CubicSpline(grid, get_body_barycentric(b, gt).xyz.to_value(u.au).T) for b in PULL}
    gc = RUBIN.get_gcrs_posvel(t)[0].xyz.to_value(u.au).T; seen = body['earth'](t.mjd) + gc
    look = np.c_[np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)]
    east = np.c_[-np.sin(ra), np.cos(ra), 0 * ra]; north = np.c_[-np.sin(dec) * np.cos(ra), -np.sin(dec) * np.sin(ra), np.cos(dec)]

    def force(x, y):
        a = np.zeros(3)
        for b, m in PULL.items(): r = body[b](x) - y[:3]; a += GM * m * r / (r @ r) ** 1.5
        return np.r_[y[3:], a]

    def path(s):
        halves = [solve_ivp(force, (t0, end), s, rtol=1e-10, atol=1e-13, dense_output=True, method='DOP853').sol for end in (grid[0] + .1, grid[-1] - .1)]
        return lambda x: np.where((x < t0)[:, None], halves[0](x)[:3].T, halves[1](x)[:3].T)

    def miss(s):
        p = path(s); far = np.linalg.norm(p(t.mjd) - seen, axis=1)
        for _ in range(3): d = p(t.mjd - far / LIGHT) - seen; far = np.linalg.norm(d, axis=1)
        d = d / far[:, None]; return np.r_[(d * east).sum(1), (d * north).sum(1)] * 206264.806

    # start: a straight line through the dots, at a guessed distance
    i = np.argsort(t.mjd); best = None
    for k in (.6, 1, 1.5):
        far = float(page['distance_million_km']) / 149.597871 * k
        q = seen + look * far; w = np.polyfit(t.mjd - t0, q, 1); s = np.r_[w[1], w[0]]
        r = least_squares(miss, s, jac='3-point', x_scale='jac', xtol=1e-12, ftol=1e-12, gtol=1e-12, max_nfev=200)
        if best is None or r.cost < best.cost: best = r
    sun = body['sun'](t0); v = body['sun'](t0, 1); r, v = best.x[:3] - sun, best.x[3:] - v
    c, s = np.cos(TILT), np.sin(TILT); turn = np.array([[1, 0, 0], [0, c, s], [0, -s, c]]); r, v = turn @ r, turn @ v
    def elements(r, v):
        a = 1 / (2 / np.linalg.norm(r) - v @ v / GM); h = np.cross(r, v); e = np.linalg.norm(np.cross(v, h) / GM - r / np.linalg.norm(r))
        return np.array([a, e, np.degrees(np.arccos(h[2] / np.linalg.norm(h))), a * (1 - e)])
    el = elements(r, v); rms = np.sqrt(2 * best.cost / len(dots))
    cov = np.linalg.inv(best.jac.T @ best.jac) * 2 * best.cost / (2 * len(dots) - 6); J = []
    for j in range(6):
        d = np.zeros(6); d[j] = 1e-6 if j < 3 else 1e-8; J.append((elements(r + turn @ d[:3], v + turn @ d[3:]) - el) / d[j])
    err = np.sqrt(np.diag(np.array(J).T @ cov @ np.array(J)))
    return [name, page['a_au'][:6], round(el[0], 4), round(err[0], 4), page['e'][:5], round(el[1], 3), page['i_deg'][:5], round(el[2], 2), round(el[3], 4), round(err[3], 4), round(rms, 3)]


if __name__ == '__main__':
    dots = {}
    for d in csv.DictReader(open(sys.argv[1])): dots.setdefault(d['label'], []).append(d)
    page = {r['label']: r for r in csv.DictReader(open(sys.argv[2]))}
    head = ['asteroid', 'a_au_page', 'a_au', 'a_error', 'e_page', 'e', 'i_page', 'i_deg', 'perihelion_au', 'perihelion_error', 'typical_miss_arcsec']
    with open('orbits.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(head); print(*head)
        for n in sorted(dots): row = fit(n, dots[n], page[n]); w.writerow(row); f.flush(); print(*row, flush=True)
