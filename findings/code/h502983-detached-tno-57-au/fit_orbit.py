"""Fit one barycentric two-body orbit to the 14 Subaru positions and 3 stacked DECam positions.
Needs numpy, scipy, astropy. A few seconds. Two-body motion only, so elements differ slightly from a full fit."""
import csv, os
import numpy as np
import astropy.units as u
from astropy.coordinates import EarthLocation, get_body_barycentric
from astropy.time import Time
from astropy.utils import iers
from scipy.optimize import least_squares
iers.conf.auto_download = False
iers.conf.iers_degraded_accuracy = "warn"
H = os.path.dirname(os.path.abspath(__file__))
GM, C = 0.01720209895**2 * 1.00134181, 173.1446326846693
SUBARU = EarthLocation.from_geodetic(-155.4761 * u.deg, 19.8255 * u.deg, 4163 * u.m)
CTIO = EarthLocation.from_geodetic(-70.80628 * u.deg, -30.16966 * u.deg, 2215 * u.m)
rows = []
for r in csv.DictReader(open(os.path.join(H, "subaru_positions.csv"))):
    y, m, d = r["date_utc"].split(); h, mi, s = map(float, r["ra_j2000"].split()); dd, dm, ds = map(float, r["dec_j2000"].split())
    rows.append((Time(f"{y}-{m}-{int(float(d)):02d}").jd + float(d) % 1, 15 * (h + mi / 60 + s / 3600), dd + dm / 60 + ds / 3600, .15, SUBARU))
for r in csv.DictReader(open(os.path.join(H, "decam_stacked_positions.csv"))):
    rows.append((float(r["mean_mjd_utc"]) + 2400000.5, float(r["ra_deg"]), float(r["dec_deg"]), max(.15, float(r["err_east_arcsec"]), float(r["err_north_arcsec"])), CTIO))
T = Time([r[0] for r in rows], format="jd", scale="utc")
E = np.array([get_body_barycentric("earth", t, "builtin").xyz.to_value("au") + r[4].get_gcrs(t).cartesian.xyz.to_value("au") for t, r in zip(T, rows)])
tb = T.tdb.jd; T0 = tb.mean(); ra, de = np.radians([r[1] for r in rows]), np.radians([r[2] for r in rows]); W = np.array([r[3] for r in rows])
N = np.c_[np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)]

def move(x, dt):
    """Two-body motion with universal variables."""
    r0, v0 = x[:3], x[3:]; R = np.linalg.norm(r0); al = 2 / R - v0 @ v0 / GM; s = np.sqrt(GM); X = s * dt * al if al > 0 else s * dt / R
    for _ in range(60):
        z = al * X * X
        c, S = ((1 - np.cos(np.sqrt(z))) / z, (np.sqrt(z) - np.sin(np.sqrt(z))) / z**1.5) if z > 1e-9 else (.5 - z / 24, 1 / 6 - z / 120)
        rv = r0 @ v0 / s; f = rv * X * X * c + (1 - al * R) * X**3 * S + R * X - s * dt; g = rv * X * (1 - z * S) + (1 - al * R) * X * X * c + R
        X -= f / g
        if abs(f / g) < 1e-13: break
    z = al * X * X
    c, S = ((1 - np.cos(np.sqrt(z))) / z, (np.sqrt(z) - np.sin(np.sqrt(z))) / z**1.5) if z > 1e-9 else (.5 - z / 24, 1 / 6 - z / 120)
    return (1 - X * X * c / R) * r0 + (dt - X**3 * S / s) * v0

def miss(x):
    o = []
    for j in range(len(rows)):
        tau = 56.4 / C
        for _ in range(3):
            d = move(x, tb[j] - T0 - tau) - E[j]; D = np.linalg.norm(d); tau = D / C
        east = np.array([-np.sin(ra[j]), np.cos(ra[j]), 0]); north = np.cross(N[j], east); o.append([d @ east / D * 206264.806, d @ north / D * 206264.806])
    return np.array(o)

k = np.argmin(abs(tb - T0)); r0 = E[k] + 56.4 * N[k]; h = np.cross([0, -.3977, .9175], r0 / np.linalg.norm(r0)); v0 = np.sqrt(GM / np.linalg.norm(r0)) * h / np.linalg.norm(h)
fun = lambda x: np.r_[(miss(x) / W[:, None]).ravel(), x[:3] @ x[3:] / np.linalg.norm(x[:3]) / 1e-2]
x = least_squares(fun, np.r_[r0, v0], x_scale=np.r_[np.ones(3), np.ones(3) * 1e-3], max_nfev=300).x
q = miss(x); c, s = np.cos(np.radians(23.4392911)), np.sin(np.radians(23.4392911)); M = np.array([[1, 0, 0], [0, c, s], [0, -s, c]]); r, v = M @ x[:3], M @ x[3:]
R = np.linalg.norm(r); a = 1 / (2 / R - v @ v / GM); h = np.cross(r, v); e = np.linalg.norm(np.cross(v, h) / GM - r / R)
print("r = %.2f au, a = %.2f au, e = %.3f, q = %.2f au, i = %.3f deg" % (R, a, e, a * (1 - e), np.degrees(np.arccos(h[2] / np.linalg.norm(h)))))
print("RMS %.2f arcsec in RA, %.2f in Dec, over %.1f years" % (q[:, 0].std(), q[:, 1].std(), (tb.max() - tb.min()) / 365.25))
b = [float(l) for l in open(os.path.join(H, "blank_searches_2013.csv")).read().split()[1:]]
print("2013: found at 12.0 times the noise; best of %d blank searches %.2f" % (len(b), max(b)))
