"""Count Fermi-LAT photons and summarize SPHEREx fluxes at J1444+7155. Needs numpy."""
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
RA, DEC = 221.1320, 71.9237
t, ra, dec, e = np.genfromtxt(os.path.join(here, "photons.csv"), delimiter=",", skip_header=1).T


def count(r0, d0, start, stop, emin=1000.0, radius=0.6):
    """Photons inside the radius, and the number expected from a ring at 2.5 to 6 degrees."""
    q = (t >= start) & (t < stop) & (e > emin)
    s = np.hypot((ra[q] - r0) * np.cos(np.radians(d0)), dec[q] - d0)
    return (s < radius).sum(), ((s > 2.5) & (s < 6)).sum() * radius ** 2 / (36 - 6.25)


T0, T1 = 61102, 61279  # 3 March to 27 August 2026
for name, x, y in (("before", t.min(), T0), ("outburst", T0, T1), ("after", T1, t.max())):
    n, b = count(RA, DEC, x, y)
    print(f"{name}: {n} photons above 1 GeV within 0.6 deg, {b:.1f} expected")
rng = np.random.default_rng(3)
n, b = count(RA, DEC, T0, T1)
best = -9
for _ in range(300):
    r, p = 3 * rng.random() ** 0.5 + 1.5, rng.random() * 2 * np.pi
    k, _ = count(RA + r * np.cos(p) / np.cos(np.radians(DEC)), DEC + r * np.sin(p), T0, T1)
    best = max(best, (k - b) / b ** 0.5)
print(f"excess {(n - b) / b ** 0.5:.1f} sigma (simple), largest at 300 random places in the field {best:.1f}")
m, lam, f, err, chi = np.genfromtxt(os.path.join(here, "spherex.csv"), delimiter=",", skip_header=1).T
for name, x, y in (("April to November 2025", 60780, 61000), ("10 April to 12 May 2026", 61130, 61180)):
    for lo, hi in ((0.7, 1.7), (1.7, 2.6), (2.6, 4.0), (4.0, 5.0)):
        q = (m > x) & (m < y) & (lam > lo) & (lam < hi) & (chi < 4)
        if q.sum() > 2:
            print(f"SPHEREx {name}, {lo} to {hi} um: median {np.median(f[q]):.0f} +- {1.25 * np.std(f[q]) / q.sum() ** 0.5:.0f} microjansky, {q.sum()} exposures")
