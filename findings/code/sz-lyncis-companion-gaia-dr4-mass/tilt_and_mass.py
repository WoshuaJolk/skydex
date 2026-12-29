"""SZ Lyncis: which orbital tilt fits the Gaia DR4 positions, and which companion mass follows.

Reads gaia_visits.csv, writes tilt_fit.csv and chart.csv, and prints the numbers in the text. Needs NumPy and SciPy.
gaia_visits.csv: DR4 epoch astrometry of source 929015208675675520, one row per visit, reduced with the public code
gaiamock.dr4 of the OpenOrbit authors. time_yr is in years from their reference epoch.
"""
import csv, os
from multiprocessing import Pool
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = next(p for p in (os.path.join(HERE, "gaia_visits.csv"), os.path.join(HERE, "data", "gaia_visits.csv")) if os.path.exists(p))
OUT = os.path.join(HERE, "results") if os.path.isdir(os.path.join(HERE, "results")) else HERE
rows = list(csv.DictReader(open(DATA)))
t, psi, pf, y, err = (np.array([float(r[k]) for r in rows]) for k in
                      ("time_yr", "scan_angle_rad", "parallax_factor", "position_mas", "error_mas"))
NOISE = 0.023                       # mas, added so that the free fit has a reduced chi-square of 1
PUBLISHED = 38.67                   # deg, tilt in arXiv:2407.00360v4
DR4 = 85.86                         # deg, tilt in the Gaia DR4 orbit


class Fit:
    """Position, proper motion and parallax are linear and projected out; the orbit size is solved linearly."""

    def __init__(self, keep=slice(None)):
        self.t, self.s, self.c = t[keep], np.sin(psi[keep]), np.cos(psi[keep])
        self.w = 1 / np.hypot(err[keep], NOISE)
        A = np.c_[self.s, self.c, self.t * self.s, self.t * self.c, pf[keep]]
        self.Q, _ = np.linalg.qr(A * self.w[:, None])
        self.Y = self.clean(y[keep] * self.w)

    def clean(self, v):
        return v - self.Q @ (self.Q.T @ v)

    def residuals(self, p, cos_i):
        """p = period/1000 d, eccentricity, phase, node, argument of periastron"""
        M = 2 * np.pi * self.t * 365.25 / (p[0] * 1000) - p[2]
        M = (M + np.pi) % (2 * np.pi) - np.pi
        E = M + 0.85 * p[1] * np.sign(np.sin(M))
        for _ in range(25):
            E -= (E - p[1] * np.sin(E) - M) / (1 - p[1] * np.cos(E))
        X, Z = np.cos(E) - p[1], np.sqrt(1 - p[1] ** 2) * np.sin(E)
        cO, sO, co, so = np.cos(p[3]), np.sin(p[3]), np.cos(p[4]), np.sin(p[4])
        a, b = co * cO - so * sO * cos_i, co * sO + so * cO * cos_i
        f, g = -so * cO - co * sO * cos_i, -so * sO + co * cO * cos_i
        m = self.clean(((b * X + g * Z) * self.s + (a * X + f * Z) * self.c) * self.w)
        return self.Y - m * (m @ self.Y) / (m @ m)

    def free(self, starts=12):
        """Tilt, period, eccentricity, chi-square with everything free"""
        rng = np.random.default_rng(0)
        best = min((least_squares(lambda p: self.residuals(p[:5], np.tanh(p[5])),
                                  [1.176, 0.2, *rng.uniform(0, 6.28, 3), rng.normal(0, 0.8)],
                                  bounds=([0.3, 0, -30, -30, -30, -4], [4, 0.95, 30, 30, 30, 4]),
                                  x_scale=[0.05, 0.1, 1, 1, 1, 1], max_nfev=150) for _ in range(starts)), key=lambda r: r.cost)
        return np.degrees(np.arccos(np.tanh(best.x[5]))), best.x[0] * 1000, best.x[1], 2 * best.cost


def chi2_at(tilt, starts=12):
    """Fixed tilt; period and eccentricity stay within 5 sigma of the published velocity orbit (1188.51 +- 7.59 d, 0.186 +- 0.009)."""
    fit, rng = Fit(), np.random.default_rng(int(tilt * 100))
    return min(2 * least_squares(fit.residuals, [1.18, 0.19, *rng.uniform(0, 6.28, 3)], args=(np.cos(np.radians(tilt)),),
                                 bounds=([1.1505, 0.141, -30, -30, -30], [1.2265, 0.231, 30, 30, 30]),
                                 max_nfev=80, x_scale=[0.02, 0.03, 1, 1, 1]).cost for _ in range(starts))


def companion(f, m1):
    """Companion mass from M2^3 / (M1 + M2)^2 = f, where f is the mass function divided by sin^3(tilt)"""
    f = np.atleast_1d(np.asarray(f, float))
    lo, hi = np.zeros(len(f)), np.full(len(f), 20.0)
    for _ in range(50):
        m = (lo + hi) / 2
        low = m**3 / (m1 + m) ** 2 < f
        lo, hi = np.where(low, m, lo), np.where(low, hi, m)
    return m


def save(name, header, table):
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        out = csv.writer(fh, lineterminator="\n")
        out.writerow(header)
        out.writerows(table)


def main():
    print("free fit: tilt %.1f deg, period %.0f d, eccentricity %.3f, chi-square %.1f for %d visits" % (*Fit().free(), len(t)))
    tilts = sorted([*range(5, 180, 5), PUBLISHED, 82, 83, 84, 84.5, 85.5, DR4, 86.5, 87, 88, 89])
    with Pool(3) as pool:
        table = list(zip(tilts, pool.map(chi2_at, tilts)))
    save("tilt_fit.csv", ["tilt_deg", "chi2"], [(x, round(v, 1)) for x, v in table])
    print("chi-square at %.2f deg: %.0f; at %.2f deg: %.1f" % (PUBLISHED, dict(table)[PUBLISHED], DR4, dict(table)[DR4]))

    # Mass function from the published velocities: K = 9.51 +- 0.09 km/s, P and e as above. DR4 tilt 85.86 +- 0.33 deg.
    rng, N = np.random.default_rng(0), 100000
    K, P, e, inc = (rng.normal(m, d, N) for m, d in ((9.51, 0.09), (1188.51, 7.59), (0.186, 0.009), (DR4, 0.33)))
    fm = 1.0361e-7 * K**3 * P * (1 - e**2) ** 1.5
    print("mass function %.3f +- %.3f Msun" % (np.median(fm), fm.std()))
    for m1 in (1.57, 1.83, 2.0):
        print("pulsating star %.2f Msun: companion %.2f (%.2f to %.2f, 68%%) at the DR4 tilt, %.2f at %.2f deg" % (
            m1, *np.percentile(companion(fm / np.sin(np.radians(inc)) ** 3, m1), [50, 16, 84]),
            np.median(companion(fm / np.sin(np.radians(PUBLISHED)) ** 3, m1)), PUBLISHED))
    f0 = np.median(fm / np.sin(np.radians(inc)) ** 3)
    print("a companion of 1.17 Msun needs a pulsating star of %.1f Msun" % ((1.17**3 / f0) ** 0.5 - 1.17))

    print("mass functions listed in the preprint (velocities 0.1031, timing 0.1365 +- 0.0031 Msun):")
    for label, f, m1 in (("velocities, star 1.83", 0.1031, 1.83), ("timing, star 1.83", 0.1365, 1.83),
                         ("timing + 3 sigma, star 2.0", 0.1365 + 3 * 0.0031, 2.0)):
        print("  %-27s %.2f Msun at %.2f deg, %.2f Msun at the DR4 tilt" % (
            label, companion(f / np.sin(np.radians(PUBLISHED)) ** 3, m1)[0], PUBLISHED, companion(f / np.sin(np.radians(DR4)) ** 3, m1)[0]))

    # Chart: companion mass against tilt, for a pulsating star of 1.83 Msun and the central values of the velocity orbit.
    f_mid = 1.0361e-7 * 9.51**3 * 1188.51 * (1 - 0.186**2) ** 1.5
    chart = []
    for x in sorted([*range(30, 91, 2), PUBLISHED, DR4]):
        m = round(float(companion(f_mid / np.sin(np.radians(x)) ** 3, 1.83)[0]), 3)
        chart.append([x, m, 1.17, m if x == PUBLISHED else "", m if x == DR4 else ""])
    save("chart.csv", ["tilt_deg", "companion_mass", "lightest_neutron_stars", "at_preprint_tilt", "at_dr4_tilt"], chart)


if __name__ == "__main__":
    main()
