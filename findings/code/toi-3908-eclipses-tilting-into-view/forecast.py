"""TOI-3908: one steady tilt rate for all TESS seasons, the rate that the known outer star can cause, and what follows. Needs numpy, scipy."""
import math
import numpy as np
from scipy.optimize import least_squares
import eclipse_model as M

PER = 2 * M.DIP
SC = {16: 1.18, 23: 1.17, 49: 1, 50: 1.04, 76: 1.03, 77: 1.06}


def chain(mass, prior=None, ratio=1.):
    """radius, share, tilt in 2022 (deg), rate (deg a year), six small time shifts"""
    def res(p):
        r = []
        for s in M.SECS:
            x, y, e, c = M.DATA[s]; m = M.curve(x - p[4 + M.SECS.index(s)], c, math.sin(math.radians(abs(p[2] + p[3] * (M.YEAR[s] - 2022)))), p[0], p[1], PER, mass); w = 1 / e ** 2; m = m + ((y - m) * w).sum() / w.sum(); r.append((y - m) / e / SC[s])
        return np.r_[np.concatenate(r), 0 if prior is None else (p[0] - prior[0]) / prior[1]]
    b = min((least_squares(res, [.57, f, 4.6, -.8] + [0] * 6, bounds=([.3, 2, 0, -3] + [-.4] * 6, [.9, 60, 12, 0] + [.4] * 6), loss="soft_l1", f_scale=3, x_scale=[.05, 3, .3, .1] + [.05] * 6) for f in (12., 17.)), key=lambda r: r.cost)
    return b


def dates(p, mass):
    a = (mass * (PER / 365.25) ** 2) ** (1 / 3) / M.SUN / p[0]; edge = math.degrees(math.asin(2 / a)); mid = 2022 - p[2] / p[3]
    return mid, mid - edge / abs(p[3]), mid + edge / abs(p[3]), edge


def depth(p, mass, year):
    a = (mass * (PER / 365.25) ** 2) ** (1 / 3) / M.SUN / p[0]; return p[1] / 2 * np.interp(a * np.sin(np.radians(abs(p[2] + p[3] * (np.asarray(year, float) - 2022)))), M.GRID, M.LOST, right=0)


def outer(m12, m3=.95, P2=248.4631, e2=.2869):
    """Largest tilt rate (deg a year) that the outer star can cause and the mutual tilt needed for a given rate."""
    a1, a2 = (m12 * (PER / 365.25) ** 2) ** (1 / 3), ((m12 + m3) * (P2 / 365.25) ** 2) ** (1 / 3)
    g1, g2 = m12 / 4 * math.sqrt(m12 * a1), m12 * m3 / (m12 + m3) * math.sqrt((m12 + m3) * a2 * (1 - e2 ** 2)); q = g1 / g2
    base = .75 * m3 / (m12 + m3) * 2 * math.pi * PER / P2 ** 2 * (1 - e2 ** 2) ** -1.5 * 365.25 * 180 / math.pi
    j = np.radians(np.arange(.5, 90, .5)); turn = base * np.cos(j) * np.sqrt(1 + q * q + 2 * q * np.cos(j)); sweep = turn * np.sin(j) / np.sqrt(1 + q * q + 2 * q * np.cos(j)); return np.degrees(j), turn, sweep


if __name__ == "__main__":
    for mass in (1.18, 1.11, 1.25):
        b = chain(mass); p = b.x; C = np.linalg.pinv(b.jac.T @ b.jac); u = np.sqrt(np.diag(C)); rng = np.random.default_rng(1); D = np.array([dates(q, mass) for q in rng.multivariate_normal(p, C, 2000)]); d = dates(p, mass)
        print(f"mass {mass}: cost {b.cost:.1f} radius {p[0]:.3f}+-{u[0]:.3f} share {p[1]:.1f}+-{u[1]:.1f} tilt 2022 {p[2]:.2f}+-{u[2]:.2f} rate {p[3]:.3f}+-{u[3]:.3f} | edge {d[3]:.2f} deg, central {d[0]:.1f}+-{D[:,0].std():.1f}, began {d[1]:.1f}+-{D[:,1].std():.1f}, end {d[2]:.1f}+-{D[:,2].std():.1f}")
        print("   depth", {y: round(float(depth(p, mass, y)), 2) for y in (2018, 2019, 2019.73, 2020.25, 2021.5, 2022.2, 2023.5, 2024.2, 2024.5, 2025.6, 2026.4, 2027, 2028, 2030, 2033, 2036)})
        j, turn, sweep = outer(mass); ok = j[sweep >= abs(p[3])]; print(f"   outer star: largest rate {sweep.max():.2f} deg/yr; mutual tilt for this rate at least {ok.min():.0f} (at most {ok.max():.0f}) deg; full turn {360/turn[np.searchsorted(j, ok.min())]:.0f} years or more")
    # ATLAS against the model: one factor for the colour
    from second_survey import atlas
    b = chain(1.18); p = b.x; q = [atlas("TOI-3908", a, c, "o", resamples=400) for a, c in ((2016, 2020), (2020, 2022), (2022, 2023), (2023, 2024), (2024, 2025), (2025, 2026), (2026, 2027))]; y = np.array([r["depth"] for r in q]); e = np.array([max(r["error"], .3) for r in q]); m = depth(p, 1.18, [r["year"] for r in q])
    k = (y * m / e ** 2).sum() / (m * m / e ** 2).sum(); print("ATLAS", np.round(y, 2), "+-", np.round(e, 2), "model", np.round(m, 2), f"factor {k:.2f} +- {(m*m/e**2).sum()**-.5:.2f} chi2 {(((y-k*m)/e)**2).sum():.1f} for {len(y)-1}; factor 1 chi2 {(((y-m)/e)**2).sum():.1f}")
