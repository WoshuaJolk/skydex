"""SZ Lyncis: which orbital tilt fits the Gaia DR4 positions, and which companion mass follows.

Reads gaia_visits.csv, writes tilt_fit.csv and chart.csv (next to this file) and prints the numbers in the text. Takes about a minute.
gaia_visits.csv: DR4 epoch astrometry of source 929015208675675520, one row per visit, reduced with the public code
gaiamock.dr4 of the OpenOrbit authors. time_yr is in years from their reference epoch.
"""
import csv, os
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "gaia_visits.csv"))))
t, psi, pf, y, err = (np.array([float(r[k]) for r in rows]) for k in
                      ("time_yr", "scan_angle_rad", "parallax_factor", "position_mas", "error_mas"))
NOISE = 0.023                       # mas, added so that the free fit has a reduced chi-square of 1
PUBLISHED = 38.67                   # deg, tilt in arXiv:2407.00360v4
w = 1 / np.hypot(err, NOISE)
s, c = np.sin(psi), np.cos(psi)

# Position, proper motion and parallax are linear; project them out.
Q, _ = np.linalg.qr(np.c_[s, c, t * s, t * c, pf] * w[:, None])
clean = lambda v: v - Q @ (Q.T @ v)
Y = clean(y * w)


def orbit(p, cos_i):
    """Residuals for p = period/1000 d, eccentricity, phase, node, argument; the orbit size is solved linearly."""
    M = 2 * np.pi * t * 365.25 / (p[0] * 1000) - p[2]
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = M + 0.85 * p[1] * np.sign(np.sin(M))
    for _ in range(25):
        E -= (E - p[1] * np.sin(E) - M) / (1 - p[1] * np.cos(E))
    X, Z = np.cos(E) - p[1], np.sqrt(1 - p[1] ** 2) * np.sin(E)
    cO, sO, co, so = np.cos(p[3]), np.sin(p[3]), np.cos(p[4]), np.sin(p[4])
    a, b = co * cO - so * sO * cos_i, co * sO + so * cO * cos_i
    f, g = -so * cO - co * sO * cos_i, -so * sO + co * cO * cos_i
    m = clean(((b * X + g * Z) * s + (a * X + f * Z) * c) * w)
    return Y - m * (m @ Y) / (m @ m)


# Fixed tilt; period and eccentricity stay within 5 sigma of the published velocity orbit (1188.51 +- 7.59 d, 0.186 +- 0.009).
LOW, HIGH = [1.1505, 0.141, -30, -30, -30], [1.2265, 0.231, 30, 30, 30]


def chi2_at(tilt, starts=12):
    rng = np.random.default_rng(int(tilt * 100))
    return min(2 * least_squares(orbit, [1.18, 0.19, *rng.uniform(0, 6.28, 3)], args=(np.cos(np.radians(tilt)),),
                                 bounds=(LOW, HIGH), max_nfev=80, x_scale=[0.02, 0.03, 1, 1, 1]).cost for _ in range(starts))


# Free fit, tilt included.
def free(p):
    return orbit(p[:5], np.tanh(p[5]))


rng = np.random.default_rng(0)
best = min((least_squares(free, [1.176, 0.2, *rng.uniform(0, 6.28, 3), rng.normal(0, 0.8)],
                          bounds=([0.3, 0, -30, -30, -30, -4], [4, 0.95, 30, 30, 30, 4]),
                          x_scale=[0.05, 0.1, 1, 1, 1, 1], max_nfev=150) for _ in range(12)), key=lambda r: r.cost)
print("free fit: tilt %.1f deg, period %.0f d, eccentricity %.3f, chi-square %.1f for %d visits" % (
    np.degrees(np.arccos(np.tanh(best.x[5]))), best.x[0] * 1000, best.x[1], 2 * best.cost, len(t)))

tilts = sorted([*range(5, 180, 5), PUBLISHED, 82, 83, 84, 84.5, 85.5, 85.86, 86.5, 87, 88, 89])
table = [(x, chi2_at(x)) for x in tilts]
with open(os.path.join(HERE, "tilt_fit.csv"), "w", newline="") as fh:
    out = csv.writer(fh, lineterminator="\n")
    out.writerow(["tilt_deg", "chi2", "published_tilt", "dr4_tilt"])
    for x, v in table:
        v = round(v, 1)
        out.writerow([x, v, v if x == PUBLISHED else "", v if x == 85.86 else ""])
print("chi-square at %.2f deg: %.0f; at 85.86 deg: %.1f" % (PUBLISHED, *(dict(table)[k] for k in (PUBLISHED, 85.86))))

# Companion mass from the published velocities (K = 9.51 +- 0.09 km/s, P, e as above) and the DR4 tilt (85.86 +- 0.33 deg).
N = 100000
K, P, e, inc = (rng.normal(m, d, N) for m, d in ((9.51, 0.09), (1188.51, 7.59), (0.186, 0.009), (85.86, 0.33)))
fm = 1.0361e-7 * K**3 * P * (1 - e**2) ** 1.5


def companion(f, m1):
    lo, hi = np.zeros(N), np.full(N, 20.0)
    for _ in range(50):
        m = (lo + hi) / 2
        low = m**3 / (m1 + m) ** 2 < f
        lo, hi = np.where(low, m, lo), np.where(low, hi, m)
    return m


for m1 in (1.57, 1.83, 2.0):
    print("pulsating star %.2f Msun: companion %.2f (%.2f to %.2f, 68%%) at the DR4 tilt, %.2f at %.2f deg" % (
        m1, *np.percentile(companion(fm / np.sin(np.radians(inc)) ** 3, m1), [50, 16, 84]),
        np.median(companion(fm / np.sin(np.radians(PUBLISHED)) ** 3, m1)), PUBLISHED))
# Chart: companion mass against tilt, for a pulsating star of 1.83 Msun and the central values of the velocity orbit.
f_mid = 1.0361e-7 * 9.51**3 * 1188.51 * (1 - 0.186**2) ** 1.5
with open(os.path.join(HERE, "chart.csv"), "w", newline="") as fh:
    out = csv.writer(fh, lineterminator="\n")
    out.writerow(["tilt_deg", "companion_mass", "lightest_neutron_stars", "at_preprint_tilt", "at_dr4_tilt"])
    for x in sorted([*range(30, 91, 2), PUBLISHED, 85.86]):
        m = round(float(companion(f_mid / np.sin(np.radians(x)) ** 3, 1.83)[0]), 3)
        out.writerow([x, m, 1.17, m if x == PUBLISHED else "", m if x == 85.86 else ""])

f0 = np.median(fm / np.sin(np.radians(inc)) ** 3)
print("a companion of 1.17 Msun needs a pulsating star of %.1f Msun" % ((1.17**3 / f0) ** 0.5 - 1.17))
