"""Is 2026 DA94 brightening more than a bare body?   python3 brightness.py   (run orbit.py first: it uses ephemeris.csv)

Magnitudes of the 17 public rows, minus the effect of the distances and of the phase angle (H, G law with G = 0.15)."""
import csv
import numpy as np
from astropy.time import Time
from orbit import EPOCH, body, fit, state, system

R = list(csv.DictReader(open("rows.csv")))
rows = np.array([[float(r[k]) for k in ("mjd_utc", "ra_deg", "dec_deg")] for r in R])
mag, band = np.array([float(r["mag"]) for r in R]), np.array([r["band"] for r in R])


def geometry(z, t):
    """distance from the Sun, from the Earth, and phase angle (deg)"""
    s, earth, out = system(z), body("earth", t)[0], []
    for k in np.argsort(-t.tdb.mjd):
        s.integrate(t.tdb.mjd[k] - EPOCH)
        p, a = s.particles[9], state(s, 0)[0]
        b = np.array([p.x, p.y, p.z]) - earth[k]
        r, d = np.linalg.norm(a), np.linalg.norm(b)
        out.append((r, d, np.degrees(np.arccos(a @ b / r / d))))
    return np.array(out[::-1]).T


def bare(r, d, phase):
    x = np.tan(np.radians(phase) / 2)
    return 5 * np.log10(r * d) - 2.5 * np.log10(0.85 * np.exp(-3.33 * x**0.63) + 0.15 * np.exp(-1.87 * x**1.22))


z = fit(rows)[0]
t = Time(rows[:, 0], format="mjd", scale="utc")
assert np.all(np.diff(rows[:, 0]) > 0)
g = geometry(z, t)
left = mag - bare(*g)
early = rows[:, 0] < 61130
for b in "rg":
    k = band == b
    print("%s: later minus February %.2f mag (%d and %d rows)" % (b, left[k & ~early].mean() - left[k & early].mean(), (k & early).sum(), (k & ~early).sum()))
bands = sorted(set(band))
A = np.array([[float(x == b) for b in bands] + [np.log10(r)] for x, r in zip(band, g[0])])
c = np.linalg.lstsq(A, left, rcond=None)[0]
s2 = ((left - A @ c)**2).sum() / (len(left) - len(c))
slope, err = c[-1], np.sqrt(s2 * np.linalg.inv(A.T @ A)[-1, -1])
print("extra slope %.1f +- %.1f mag per factor 10 in solar distance (0 = bare body), scatter %.2f mag" % (slope, err, s2**0.5))
assert slope > 3 * err
E = list(csv.DictReader(open("ephemeris.csv")))
last = left[(band == "r") & ~early].mean()
r_last = g[0][(band == "r") & ~early].mean()
for e in E:
    r, d, p = (float(e[k]) for k in ("sun_distance_au", "earth_distance_au", "phase_deg"))
    m = last + bare(r, d, p)
    print(e["date_0h_utc"], "r %.1f if nothing changes after May 2026, %.1f if the same trend went on" % (m, m + slope * np.log10(r / r_last)))
