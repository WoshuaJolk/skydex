"""Gaia DR4 1818127211943458048: curved path in the Gaia passes, offset in Pan-STARRS, and the companion mass."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    return np.loadtxt(os.path.join(HERE, name), delimiter=",", skiprows=1)


year, angle, plx, pos, err, _ = read("gaia_passes.csv").T
s, c, t = np.sin(np.radians(angle)), np.cos(np.radians(angle)), year - year.mean()
sigma = np.hypot(err, 0.08)
straight = np.c_[s, c, s * t, c * t, plx]
curved = np.c_[straight, s * t**2 / 2, c * t**2 / 2, s * t**3 / 6, c * t**3 / 6]
for label, a in (("straight path", straight), ("curved path", curved)):
    q = np.linalg.lstsq(a / sigma[:, None], pos / sigma, rcond=None)[0]
    print(f"Gaia, {label}: chi squared {(((pos - a @ q) / sigma) ** 2).sum():.0f} for {pos.size - a.shape[1]} degrees of freedom")
print(f"   acceleration {q[5]:.2f} east, {q[6]:.2f} north mas per year squared")

target, x, y, mag, de, dn = read("panstarrs_offsets.csv").T
target = target == 1
a = np.c_[np.ones(x.size), x / 100, y / 100]
for label, d in (("east", de), ("north", dn)):
    k = ~target
    for _ in range(4):
        r = d - a @ np.linalg.lstsq(a[k], d[k], rcond=None)[0]
        k = ~target & (np.abs(r) < 3.5 * 1.48 * np.median(np.abs(r[k])))
    like = ~target & (np.abs(mag - mag[target]) < 1.3)
    print(f"Pan-STARRS 2011.7, {label}: star {r[target][0]:.1f} mas off the straight Gaia path, scatter of {like.sum()} similar stars {1.48 * np.median(np.abs(r[like])):.1f} mas")

d = read("orbit_draws.csv")
for flag, label in ((0, "all Gaia passes"), (1, "strongest pass left out")):
    m = d[d[:, 0] == flag]
    lo, mid, hi = np.percentile(m[:, 3], [2.5, 50, 97.5])
    print(f"{label}: companion {mid:.1f} solar masses (95 percent: {lo:.1f} to {hi:.0f}), below 3 in {100 * (m[:, 3] < 3).mean():.1f} percent,"
          f" below 1.4 in {100 * (m[:, 3] < 1.4).mean():.1f} percent; period {np.median(m[:, 1]):.0f} years")
