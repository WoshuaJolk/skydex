"""Where was every asteroid, 1949 to 2002, as seen from Palomar, Siding Spring or La Silla?

Orbits: JPL Small-Body Database, epoch 2026-06-09, all asteroids with a number or seen over more than 700 days. Two calculations carry them back:
near()   near.c, fast: Sun, planets, Moon and Pluto. Finds the asteroids in a field, to a few arcsec.
exact()  integrate.c: also the pull of 16 big asteroids and relativity. Agrees with JPL Horizons to a few tenths of an arcsec."""
import os, shutil, subprocess, warnings
import numpy as np
warnings.filterwarnings("ignore")
from jplephem.spk import SPK
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get("DATA", os.path.join(HERE, "data")); path = lambda *n: os.path.join(DATA, *n)
AU, LIGHT, GM, EPOCH, STEP, KEEP, AS = 149597870.700, 173.1446326742403, 0.2959122082855911e-3, 2461200.5, -2.0, 4, 206264.806      # km, au/day, au3/day2, JD, days, steps per node, arcsec per radian
K = SPK.open(path("de440.bsp")); BIG = np.array([1, 2, 3, 4, 7, 10, 15, 16, 31, 52, 65, 87, 88, 107, 511, 704]); body = lambda a, b, t: K[a, b].compute(t).T / AU
SITE = {"PAL": (243.14022, .836325, .546877), "SSO": (149.0661, .855595, -.516262), "ESO": (289.2660, .873440, -.486052)}               # east longitude, parallax constants (Minor Planet Center)
_Y = [1945, 1950, 1955, 1960, 1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000, 2005]; _T = [26.8, 29.1, 31.1, 33.2, 35.7, 40.2, 45.5, 50.5, 54.3, 56.9, 60.8, 63.8, 64.7]
tt = lambda ut: ut + np.interp(2000 + (np.asarray(ut) - 2451545) / 365.25, _Y, _T) / 86400                                             # Universal Time to Terrestrial Time
wrap = lambda z: (z + 180) % 360 - 180
SHIFTS = np.array([-3., -1.5, 0., 1.5, 3.])                                                                                            # days around the time at which near() gives offsets


class Orbits:
    """el: e, a, i, node, perihelion, mean anomaly, H, G. id: the number, or 1e7 + place in the list"""

    def __init__(s): z = np.load(path("orbits.npz")); s.el, s.id, s.pdes, s.name, s.first = (z[k] for k in ("el", "id", "pdes", "name", "first"))

    def row(s, ids): return np.searchsorted(s.id, ids)


def start(el):
    """barycentric states (au, au/day, equator of J2000) at EPOCH"""
    e, a, i, om, w, M = el[:, :6].T; i, om, w, M = map(np.radians, (i, om, w, M)); Q = M + e * np.sin(M)
    for _ in range(80): Q -= (Q - e * np.sin(Q) - M) / (1 - e * np.cos(Q))
    n = np.sqrt(GM / a ** 3); f = 1 - e * np.cos(Q); b = np.sqrt(1 - e * e); ob = np.radians(84381.448 / 3600)
    P = np.cos(om) * np.cos(w) - np.sin(om) * np.sin(w) * np.cos(i), np.sin(om) * np.cos(w) + np.cos(om) * np.sin(w) * np.cos(i), np.sin(w) * np.sin(i)
    R = -np.cos(om) * np.sin(w) - np.sin(om) * np.cos(w) * np.cos(i), -np.sin(om) * np.sin(w) + np.cos(om) * np.cos(w) * np.cos(i), np.cos(w) * np.sin(i)
    def turn(x, y): X, Y, Z = (p * x + q * y for p, q in zip(P, R)); return np.stack([X, Y * np.cos(ob) - Z * np.sin(ob), Y * np.sin(ob) + Z * np.cos(ob)], 1)
    s, v = K[0, 10].compute_and_differentiate(EPOCH); return np.concatenate([turn(a * (np.cos(Q) - e), a * b * np.sin(Q)) + s / AU, turn(-a * n / f * np.sin(Q), a * n * b / f * np.cos(Q)) + v / AU], 1)


def planets(f, S, h):
    """places of the planets at the 12 stages of each of S steps of h days"""
    from scipy.integrate._ivp import dop853_coefficients as rk
    os.makedirs(os.path.dirname(f), exist_ok=True); np.concatenate([rk.A[:12, :12].ravel(), rk.B]).astype("f8").tofile(os.path.dirname(f) + "/rk.bin")
    if os.path.exists(f) and os.path.getsize(f) >= S * 12 * 11 * 24: return
    with open(f, "wb") as o:
        for q in range(0, S, 500): T = (EPOCH + h * (np.arange(q, min(S, q + 500))[:, None] + rk.C[:12][None, :])).ravel(); e = body(0, 3, T); np.stack([body(0, 10, T), body(0, 1, T), body(0, 2, T), e + body(3, 399, T), e + body(3, 301, T)] + [body(0, i, T) for i in range(4, 10)], 1).tofile(o)


def program(name, *flags):
    exe = path(name + ".exe")
    if not os.path.exists(exe): subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-fopenmp", os.path.join(HERE, name + ".c"), "-o", exe, "-lm"], check=True)
    return exe


sidereal = lambda ut: (280.46061837 + 360.98564736629 * (ut - 2451545) + .000387933 * ((ut - 2451545) / 36525) ** 2) % 360


def eye(ut, site):
    """the observatory, barycentric (au)"""
    t, th, g = tt(ut), np.radians(sidereal(ut) + site[:, 0]), 6378.137 / AU; return body(0, 3, t) + body(3, 399, t) + np.stack([g * site[:, 1] * np.cos(th), g * site[:, 1] * np.sin(th), g * site[:, 2]], 1)


def near(el, ut, ra, de, site, vmax, sep):
    """asteroids el brighter than vmax within sep arcsec of the places at the times (JD, UT): query, row of el, offsets east and north in the tangent plane at ut + SHIFTS (arcsec), magnitude; sorted by query"""
    d = path("near"); t = tt(ut); nd = np.rint((EPOCH - t) / 8).astype(int); od = np.argsort(nd, kind="stable"); S = int(nd.max()); planets(d + "/planets.bin", S, -8.); s, v = K[0, 10].compute_and_differentiate(EPOCH - 8. * np.arange(S + 1)); np.concatenate([s.T / AU, v.T / AU], 1).tofile(d + "/sun.bin")
    a, b = np.radians(ra), np.radians(de); seen = lambda u: eye(u, site) - body(0, 10, tt(u)); np.concatenate([nd[:, None], (t - EPOCH + 8 * nd)[:, None], seen(ut), np.stack([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)], 1)] + [seen(ut + e) for e in SHIFTS], 1)[od].tofile(d + "/lines5.bin")
    SHIFTS.tofile(d + "/shifts.bin"); start(el).tofile(d + "/start.bin"); el[:, 6].astype("f8").tofile(d + "/hmag.bin"); subprocess.run([program("near"), d, str(S), str(len(el)), "-8", str(len(ut)), str(sep), str(vmax)], check=True, stderr=subprocess.DEVNULL)
    r = np.fromfile(d + "/near5.bin", dtype=np.dtype([("q", "i4"), ("a", "i4"), ("o", "f4", (5, 2)), ("D", "f4"), ("h", "f4")])); os.remove(d + "/near5.bin"); q = od[r["q"]]; s = np.argsort(q, kind="stable"); r = r[s]; return q[s], r["a"], r["o"], (el[r["a"], 6] + 5 * np.log10(r["D"] * r["h"]) + .3).astype("f4")


node = lambda ut: np.rint((EPOCH - tt(ut)) / (-STEP * KEEP)).astype(int)


def exact(el, big, which, ut, site):
    """right ascension, declination (J2000, degrees), motion east and north (arcsec per hour), magnitude of asteroid el[which[j]] at time ut[j]"""
    d = path("exact"); nd = node(ut); u, back = np.unique(nd.astype(np.int64) * 10 ** 7 + which + len(big), return_inverse=True); S = int(u[-1] // 10 ** 7) * KEEP; planets(d + "/planets.bin", S, STEP)
    start(np.concatenate([big, el])).tofile(d + "/start.bin"); np.stack([u // 10 ** 7, u % 10 ** 7], 1).astype(np.int32).tofile(d + "/want.bin")
    subprocess.run([program("integrate"), d, str(S), str(len(big) + len(el)), str(KEEP), str(STEP), str(len(big)), str(len(u))], check=True, env=dict(os.environ, OMP_WAIT_POLICY="passive")); X = np.fromfile(d + "/out.bin").reshape(-1, 6)[back]
    a, b, D, h, ph = place(X, nd, ut, site); a1, b1 = place(X, nd, ut + 1 / 24., site)[:2]; f = np.tan(ph / 2); H, g = el[which, 6], el[which, 7]; V = H + 5 * np.log10(h * D) - 2.5 * np.log10((1 - g) * np.exp(-3.33 * f ** .63) + g * np.exp(-1.87 * f ** 1.22))
    return a, b, wrap(a1 - a) * np.cos(np.radians(b)) * 3600, (b1 - b) * 3600, V


def place(X, nd, ut, site):
    """right ascension and declination (degrees), distances from the observatory and the Sun (au), phase angle (radians) from the states X at the nodes nd"""
    t = tt(ut); tn = EPOCH + nd * STEP * KEEP; un, iv = np.unique(tn, return_inverse=True); s, v = K[0, 10].compute_and_differentiate(un); r, v = X[:, :3] - s.T[iv] / AU, X[:, 3:] - v.T[iv] / AU; sun = body(0, 10, t); e = eye(ut, site)
    r2 = (r * r).sum(1); u = GM / r2 ** 1.5; p = (r * v).sum(1) / r2; q = (v * v).sum(1) / r2 - u; lt = 0.
    for _ in range(3):
        d = t - lt - tn; f = 1 - u * d ** 2 / 2 + u * p * d ** 3 / 2 + u * (3 * q - 15 * p * p + u) * d ** 4 / 24 + u * p * (7 * p * p - 3 * q - u) * d ** 5 / 8
        y = r * f[:, None] + v * (d - u * d ** 3 / 6 + u * p * d ** 4 / 4 + u * (9 * q - 45 * p * p + u) * d ** 5 / 120)[:, None] + sun - e; D = np.sqrt((y * y).sum(1)); lt = D / LIGHT
    h = y + e - sun; hel = np.sqrt((h * h).sum(1)); return np.degrees(np.arctan2(y[:, 1], y[:, 0])) % 360, np.degrees(np.arcsin(y[:, 2] / D)), D, hel, np.arccos(np.clip((h * y).sum(1) / hel / D, -1, 1))
