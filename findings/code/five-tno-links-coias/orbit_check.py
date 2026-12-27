"""Refit a barycentric orbit to the positions and predict each night from the others.

Usage: python3 orbit_check.py observations.txt orbits.csv
observations.txt holds MPC 80-column lines; orbits.csv gives the starting orbit and the tracklets of each object.
Needs numpy, scipy and astropy. Two-body motion about the Solar System barycentre, which is enough for bodies beyond Neptune over three years.
"""
import collections, csv, math, sys
import numpy as np
from scipy.optimize import least_squares
from astropy.coordinates import EarthLocation, get_body_barycentric
from astropy.time import Time
from astropy.utils import iers
import astropy.units as u

iers.conf.auto_download = False
iers.conf.iers_degraded_accuracy = "ignore"
GM, C, ARC, EPS = 0.01720209895 ** 2 * 1.00134, 173.14463, 206264.806, math.radians(23.4392911)
MK = EarthLocation.from_geodetic(-155.4761 * u.deg, 19.8255 * u.deg, 4139 * u.m)


def read(path):
    out = collections.defaultdict(list)
    for l in open(path):
        if len(l) < 79:
            continue
        y, m, d = l[15:32].split()
        r, e = l[32:44].split(), l[44:56].split()
        t = Time("%s-%s-%02d" % (y, m, int(float(d))), scale="utc", location=MK).jd + float(d) % 1
        dec = float(e[0][1:]) + float(e[1]) / 60 + float(e[2]) / 3600
        out[l[5:12].strip()].append((t, 15 * (float(r[0]) + float(r[1]) / 60 + float(r[2]) / 3600), -dec if e[0][0] == "-" else dec))
    return out


class Data:
    def __init__(self, rows):
        a = np.array(sorted(rows))
        t = Time(a[:, 0], format="jd", scale="utc", location=MK)
        self.t = t.tdb.jd
        self.night = np.floor(a[:, 0] + 0.5).astype(int)
        e = get_body_barycentric("earth", t).xyz.to(u.au).value
        self.o = e + MK.get_gcrs(t).cartesian.xyz.to(u.au).value
        r, d = np.radians(a[:, 1]), np.radians(a[:, 2])
        self.a = np.array([-np.sin(r), np.cos(r), 0 * r])
        self.d = np.array([-np.sin(d) * np.cos(r), -np.sin(d) * np.sin(r), np.cos(d)])


def place(p, ep, t):
    """Barycentric equatorial position; p = a, e, i, node, peri, M (degrees) at epoch ep."""
    a, e = p[:2]
    i, n, w, M = np.radians(p[2:6])
    M = M + math.sqrt(GM / a ** 3) * (t - ep)
    E = M + e * np.sin(M)
    for _ in range(40):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y = a * (np.cos(E) - e), a * math.sqrt(1 - e * e) * np.sin(E)
    X = (math.cos(w) * math.cos(n) - math.sin(w) * math.sin(n) * math.cos(i)) * x - (math.sin(w) * math.cos(n) + math.cos(w) * math.sin(n) * math.cos(i)) * y
    Y = (math.cos(w) * math.sin(n) + math.sin(w) * math.cos(n) * math.cos(i)) * x - (math.sin(w) * math.sin(n) - math.cos(w) * math.cos(n) * math.cos(i)) * y
    Z = math.sin(w) * math.sin(i) * x + math.cos(w) * math.sin(i) * y
    return np.array([X, Y * math.cos(EPS) - Z * math.sin(EPS), Y * math.sin(EPS) + Z * math.cos(EPS)])


def state(p, ep, t0):
    h = 0.05
    return np.r_[place(p, ep, t0), (place(p, ep, t0 + h) - place(p, ep, t0 - h)) / (2 * h)]


def move(s, dt):
    """Two-body motion by universal variables, vectorised over dt."""
    x, v = s[:3], s[3:]
    r0, rv, al = np.linalg.norm(x), x @ v, 2 / np.linalg.norm(x) - v @ v / GM
    q = math.sqrt(GM)
    k = q * dt / r0
    for _ in range(60):
        z = al * k * k
        zs = np.where(abs(z) < 1e-8, 1e-8, z)
        w = np.sqrt(abs(zs))
        c = np.where(zs > 0, (1 - np.cos(w)) / zs, (np.cosh(np.minimum(w, 50)) - 1) / -zs)
        d = np.where(zs > 0, (w - np.sin(w)) / w ** 3, (np.sinh(np.minimum(w, 50)) - w) / w ** 3)
        c, d = np.where(abs(z) < 1e-4, 0.5 - z / 24, c), np.where(abs(z) < 1e-4, 1 / 6 - z / 120, d)
        f = rv / q * k * k * c + (1 - al * r0) * k ** 3 * d + r0 * k - q * dt
        k = k - f / (rv / q * k * (1 - z * d) + (1 - al * r0) * k * k * c + r0)
    F, G = 1 - k * k / r0 * c, dt - k ** 3 / q * d
    return x[:, None] * F + v[:, None] * G


def resid(s, D, t0, q=slice(None)):
    t, o = D.t[q], D.o[:, q]
    lt = np.zeros(len(t))
    for _ in range(3):
        z = move(s, t - lt - t0) - o
        lt = np.linalg.norm(z, axis=0) / C
    z = z / np.linalg.norm(z, axis=0)
    return np.array([(z * D.a[:, q]).sum(0), (z * D.d[:, q]).sum(0)]) * ARC


def elements(s):
    x, v = s[:3], s[3:]
    a = 1 / (2 / np.linalg.norm(x) - v @ v / GM)
    h = np.cross(x, v)
    e = np.linalg.norm(np.cross(v, h) / GM - x / np.linalg.norm(x))
    i = math.degrees(math.acos((h[2] * math.cos(EPS) - h[1] * math.sin(EPS)) / np.linalg.norm(h)))
    return a, e, i, np.linalg.norm(x)


def fit(D, s0, t0, q):
    k = np.r_[[1e-3] * 3, [1e-6] * 3]
    r = least_squares(lambda p: resid(s0 + p * k, D, t0, q).ravel() / 0.15, np.zeros(6), x_scale="jac", diff_step=1e-4, max_nfev=80)
    return s0 + r.x * k


if __name__ == "__main__":
    obs = read(sys.argv[1])
    for r in csv.DictReader(open(sys.argv[2])):
        D = Data([x for t in r["tracklets"].split() for x in obs[t]])
        t0 = D.t.mean()
        s0 = state([float(r[k]) for k in ("a_au", "e", "i_deg", "node_deg", "peri_deg", "mean_anomaly_deg")], float(r["epoch_jd_tdb"]), t0)
        given = resid(s0, D, t0)
        s = fit(D, s0, t0, slice(None))
        z = resid(s, D, t0)
        rms = lambda y: math.sqrt((y ** 2).sum(0).mean())
        print("%s: %d positions, %d nights, %.0f days" % (r["object"], len(D.t), len(set(D.night)), np.ptp(D.t)))
        print("   listed orbit rms %.2f arcsec; refit rms %.2f arcsec (radial), a %.1f au, e %.2f, i %.2f deg, %.1f au from the barycentre" % ((rms(given), rms(z)) + elements(s)))
        miss = []
        for n in sorted(set(D.night)):
            b = fit(D, s, t0, D.night != n)
            miss.append("%.2f" % np.hypot(*resid(b, D, t0, D.night == n).mean(1)))
        print("   each night predicted from the others, miss in arcsec: " + ", ".join(miss))
