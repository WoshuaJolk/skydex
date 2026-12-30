"""Refits the 14 objects from sightings.csv (Rubin alerts, 2026) and sightings-2025.csv (Minor Planet Center).
Needs numpy, scipy, pandas and astropy. Two-body orbits about the Solar System's centre of mass, seen from Rubin."""
import os, numpy as np, pandas as pd
from astropy.time import Time
from astropy.coordinates import EarthLocation, get_body_barycentric
import astropy.units as u
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__))
GM = 0.01720209895**2 * 1.0013418
EPS = np.radians(23.43929111)
RUBIN = EarthLocation.from_geodetic(-70.7494*u.deg, -30.2446*u.deg, 2663*u.m)

def observer(t):
    T = Time(t, format='mjd', scale='tai')
    e, g = get_body_barycentric('earth', T), RUBIN.get_gcrs_posvel(T)[0]
    return np.array([(e.x+g.x).to_value(u.au), (e.y+g.y).to_value(u.au), (e.z+g.z).to_value(u.au)]).T

def move(y, dt):
    X, V = y[:3], y[3:]; r = np.linalg.norm(X); a = 1/(2/r - V@V/GM)
    if a < 0: return X + V*dt[:, None]
    n = np.sqrt(GM/a**3); s = X@V/np.sqrt(GM*a); ec = 1 - r/a; M = n*dt; E = M.copy()
    for _ in range(30): E -= (E - ec*np.sin(E) + s*(1-np.cos(E)) - M)/(1 - ec*np.cos(E) + s*np.sin(E))
    return (1 - a/r*(1-np.cos(E)))[:, None]*X + (dt + (np.sin(E)-E)/n)[:, None]*V

def misses(y, t, t0, ra, dec, O):
    Q = move(y, t-t0) - O; Q = move(y, t-t0-np.linalg.norm(Q, axis=1)*0.0057755183) - O
    a = np.degrees(np.arctan2(Q[:, 1], Q[:, 0])); d = np.degrees(np.arcsin(Q[:, 2]/np.linalg.norm(Q, axis=1)))
    return ((a-ra+180) % 360-180)*np.cos(np.radians(dec))*3600, (d-dec)*3600

def fit(t, ra, dec, sig, starts):
    O, t0, best = observer(t), t.mean(), None
    unit = lambda k: np.array([np.cos(np.radians(dec[k]))*np.cos(np.radians(ra[k])), np.cos(np.radians(dec[k]))*np.sin(np.radians(ra[k])), np.sin(np.radians(dec[k]))])
    i, j = t.argmin(), t.argmax()
    for z in starts:
        A, B = O[i]+z*unit(i), O[j]+z*unit(j); V = (B-A)/(t[j]-t[i])
        if V@V > 2*GM/np.linalg.norm(A): V *= np.sqrt(GM/np.linalg.norm(A))/np.linalg.norm(V)
        s = least_squares(lambda y: np.r_[tuple(m/sig for m in misses(y, t, t0, ra, dec, O))], np.r_[A+V*(t0-t[i]), V], x_scale=np.r_[1, 1, 1, 1e-4, 1e-4, 1e-4], max_nfev=200)
        if best is None or s.cost < best.cost: best = s
    return best.x, t0, np.hypot(*misses(best.x, t, t0, ra, dec, O))

def elements(y):
    R = np.array([[1, 0, 0], [0, np.cos(EPS), np.sin(EPS)], [0, -np.sin(EPS), np.cos(EPS)]]); X, V = R@y[:3], R@y[3:]
    r = np.linalg.norm(X); h = np.cross(X, V); a = 1/(2/r - V@V/GM)
    return a, np.linalg.norm(np.cross(V, h)/GM - X/r), np.degrees(np.arccos(h[2]/np.linalg.norm(h))), r

def state(c):
    """catalogue row -> position and speed at its epoch"""
    a, e, i, n, w, M = float(c.a_au), float(c.e), *np.radians([float(c.i_deg), float(c.node_deg), float(c.peri_deg), float(c.M_deg)]); E = M
    for _ in range(50): E -= (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    P = np.array([a*(np.cos(E)-e), a*np.sqrt(1-e*e)*np.sin(E), 0]); r = a*(1-e*np.cos(E)); V = np.sqrt(GM*a)/r*np.array([-np.sin(E), np.sqrt(1-e*e)*np.cos(E), 0])
    rz = lambda q: np.array([[np.cos(q), -np.sin(q), 0], [np.sin(q), np.cos(q), 0], [0, 0, 1]]); rx = lambda q: np.array([[1, 0, 0], [0, np.cos(q), -np.sin(q)], [0, np.sin(q), np.cos(q)]])
    R = rx(EPS)@rz(n)@rx(i)@rz(w); return np.r_[R@P, R@V]

if __name__ == '__main__':
    cat = pd.read_csv(os.path.join(HERE, 'catalog.csv')); S = pd.read_csv(os.path.join(HERE, 'sightings.csv')); B = pd.read_csv(os.path.join(HERE, 'sightings-2025.csv'), dtype={'stn': str})
    B['mjd_tai'] = Time([x.rstrip('Z') for x in B.obstime], scale='utc').tai.mjd
    print('Found again: one orbit through 2025 and 2026')
    for c in cat[cat.group == 'found again'].itertuples():
        g, b = S[S.object == c.object], B[B.object == c.object]; t, ra, dec = (np.r_[g[k].values, b[k].values].astype(float) for k in ('mjd_tai', 'ra', 'dec'))
        y, t0, m = fit(t, ra, dec, np.r_[np.full(len(g), .1), np.where(b.stn == 'X05', .12, .35)], [c.sun_distance_au*k for k in (.9, 1, 1.1)]); a, e, i, r = elements(y)
        print(f'  {c.object}: a {a:.2f} au (table {c.a_au:.2f}), e {e:.3f}, tilt {i:.2f}, worst miss {m.max():.2f} arcsec over {len(t)} sightings')
    print('Unlisted: how well the orbit in the table fits the sightings')
    for c in cat[cat.group == 'unlisted'].itertuples():
        g = S[S.object == c.object]; t = g.mjd_tai.values; m = np.hypot(*misses(state(c), t, c.epoch_mjd_tai, g.ra.values, g.dec.values, observer(t)))
        print(f'  {c.object}: {c.sun_distance_au} au ({c.sun_distance_low} to {c.sun_distance_high}), worst miss {m.max():.2f} arcsec over {len(t)} sightings')
