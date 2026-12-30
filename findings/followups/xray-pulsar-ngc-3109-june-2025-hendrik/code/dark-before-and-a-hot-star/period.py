"""period.py: the entry's photon times moved to the center of the Solar System, the period, its change, and made-up copies.

python3 period.py FOLDER     FOLDER holds srcs.fits.gz (ESA's source list of 0904550101, for the start time) and ros.asc.gz (XMM's orbit file)
Writes sun-center.csv and pieces.csv. The printed text is in period.txt. Needs numpy, scipy, astropy.
"""
import csv, gzip, os, sys, time
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, *[".."] * 4, "code", "xray-pulsar-ngc-3109-june-2025-hendrik")
DATA = sys.argv[1]
C = 299792.458
F0 = 1 / 46.6653
start = Time(fits.getheader(f"{DATA}/srcs.fits.gz", 0)["DATE-OBS"], scale="utc")

# XMM's place, km from the Earth's center, every few minutes
lines = gzip.open(f"{DATA}/ros.asc.gz", "rt").read().split("\n")
orbit = np.array([[51544 + float(lines[i + 1].split()[3])] + [float(v) for v in lines[i + 2].split()[1:4]] for i in range(0, len(lines) - 2, 3)])
ra, dec = np.radians([150.7615, -26.1430])
way = np.array([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])
grid = np.arange(0, 90001, 500.0)
when = start + grid / 86400
earth = get_body_barycentric("earth", when).xyz.to_value("km").T @ way / C
craft = np.array([np.interp(when.mjd, orbit[:, 0], orbit[:, k]) for k in (1, 2, 3)]).T @ way / C
with open(f"{HERE}/sun-center.csv", "w") as f:
    f.write("seconds,delay_of_earth_s,delay_of_xmm_s\n" + "".join(f"{g:.0f},{e:.6f},{c:.6f}\n" for g, e, c in zip(grid, earth, craft)))
photons = {c: np.loadtxt(f"{PAGE}/arrival_times_{c}.txt") for c in ("mos1", "mos2", "pn")}
photons["MOS1 and MOS2"] = np.concatenate([photons["mos1"], photons["mos2"]])
photons["all"] = np.concatenate([photons["MOS1 and MOS2"], photons["pn"]])
moved = {k: np.sort(v + np.interp(v, grid, earth + craft)) for k, v in photons.items()}
middle = (moved["all"].min() + moved["all"].max()) / 2
x = moved["all"] - middle
half = x.max()


def power(t, f, fd, waves):
    turn = f * t + 0.5 * fd * t * t
    return sum(abs(np.exp(2j * np.pi * k * turn).sum()) ** 2 for k in waves) * 2 / len(t)


def best(t, waves=(1, 2, 4)):
    """highest power: steady, then with a change. Period in the middle of the recording"""
    f = F0 + np.arange(-40, 41) * 1e-7
    f = f[np.argmax([power(t, v, 0, waves) for v in f])]
    a = minimize(lambda p: -power(t, f + p[0] * 1e-7, 0, waves), [0], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-3, initial_simplex=[[-1], [1]]))
    g = np.arange(-15, 16) * 1e-11
    s = g[np.argmax([power(t, f, v, waves) for v in g])]
    b = minimize(lambda p: -power(t, f + p[0] * 1e-7, s + p[1] * 1e-11, waves), [0, 0], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-3, initial_simplex=[[-1, -1], [1, -1], [0, 1]]))
    f1, fd = f + b.x[0] * 1e-7, s + b.x[1] * 1e-11
    return 1 / f1, -fd / f1**2, -b.fun + a.fun


print("Period in the middle of the recording, its change (seconds per second), gain in power against a steady period")
for name in ("all", "pn", "MOS1 and MOS2"):
    print(f"  {name}, waves 1, 2 and 4: %.5f s  %.2e  %.1f" % best(moved[name] - middle))
for waves in ((2,), (4,), (1, 2), (1, 2, 3, 4), (1, 2, 3, 4, 5, 6)):
    print(f"  all, waves {waves}: %.5f s  %.2e  %.1f" % best(x, waves))
raw = np.sort(photons["all"])
print("  all, not moved: %.5f s  %.2e  %.1f" % best(raw - middle))
earth_only = np.sort(photons["all"] + np.interp(photons["all"], grid, earth))
print("  all, Earth's place only: %.5f s  %.2e  %.1f" % best(earth_only - (earth_only.min() + earth_only.max()) / 2))

# ten pieces: how late or early the pulse comes, from the second wave (two maxima per turn, nine tenths of the signal)
edges = np.linspace(-half, half, 11)
rows = []
for a, b in zip(edges, edges[1:]):
    q = x[(x >= a) & (x <= b)]
    z = np.exp(4j * np.pi * F0 * q).sum()
    rows.append([(a + b) / 2, len(q), np.angle(z) / (4 * np.pi) / F0, np.sqrt(len(q) / 2) / abs(z) / (4 * np.pi) / F0])
rows = np.array(rows)
w = 1 / rows[:, 3]
for degree, name in ((1, "steady"), (2, "steady change"), (3, "one term more")):
    M = np.vander(rows[:, 0] / half, degree + 1)
    p, *_ = np.linalg.lstsq(M * w[:, None], rows[:, 2] * w, rcond=None)
    miss = (((rows[:, 2] - M @ p) * w) ** 2).sum()
    print(f"  ten pieces, {name}: chi square {miss:.1f} for {10 - degree - 1}" + (f", change {2 * p[0] / half**2 / F0:.2e}" if degree == 2 else ""))
with open(f"{HERE}/pieces.csv", "w") as f:
    f.write("seconds_from_the_middle,photons,pulse_late_by_s,error_s\n" + "".join(f"{a:.1f},{n:.0f},{y:.4f},{e:.4f}\n" for a, n, y, e in rows))
print("  photons in 20 equal pieces of time:", np.histogram(x, 20)[0].tolist())
near = [np.mean([2 / len(x) * abs(np.exp(2j * np.pi * (k * F0 + o / (2 * half)) * x).sum()) ** 2 for o in range(-60, 61) if abs(o) > 8]) for k in (1, 2, 3, 4)]
print("  power beside the four waves (noise alone gives 2):", " ".join(f"{v:.2f}" for v in near))

# made-up copies, photons in 150 pieces so that one copy takes a few milliseconds
cut = np.linspace(-half - 1, half + 1, 151)
mid = (cut[1:] + cut[:-1]) / 2
df, dfd = np.arange(-40, 41) * 2.5e-8, np.linspace(-1.6e-10, 1.6e-10, 81)
K = {k: (np.exp(2j * np.pi * k * np.outer(df, mid)), np.exp(1j * np.pi * k * np.outer(dfd, mid**2))) for k in (1, 2, 4)}


def quick(t):
    i = np.clip(np.searchsorted(cut, t) - 1, 0, 149)
    M = 0
    for k, (A, B) in K.items():
        z = np.exp(2j * np.pi * k * F0 * t)
        M = M + abs((A * (np.bincount(i, z.real, 150) + 1j * np.bincount(i, z.imag, 150))) @ B.T) ** 2 * 2 / len(t)
    j, k = np.unravel_index(M.argmax(), M.shape)
    top = lambda v, n, g: g[n] + 0.5 * (v[n - 1] - v[n + 1]) / (v[n - 1] - 2 * v[n] + v[n + 1]) * (g[1] - g[0]) if 0 < n < len(v) - 1 else g[n]
    return 1 / (F0 + top(M[:, k], j, df)), -top(M[j], k, dfd) / F0**2, M.max() - M[:, 40].max()


change = quick(x)
print("Quick program, real photons: %.5f s  %.2e  %.1f" % change)
turn = F0 * x + 0.5 * -change[1] * F0**2 * x * x
g = (np.arange(4096) + 0.5) / 4096
shape = np.clip(1 + sum((2 * np.exp(-2j * np.pi * k * turn).mean() * np.exp(2j * np.pi * k * g)).real for k in range(1, 7)), 0.02, None)
rng = np.random.default_rng(97)


def copy(kind, per_s=0.0):
    n = np.histogram(x, 40)[0] / len(x)
    if kind == "light doubles":
        n = np.linspace(1, 2, 40) / np.linspace(1, 2, 40).sum()
    q = -half + (rng.choice(40, len(x), p=n) + rng.random(len(x))) * half / 20
    if kind == "one maximum grows, the other shrinks":
        s = np.sin(2 * np.pi * (g - 0.25)) * 0.3
        up, down = (np.cumsum(shape * v) / np.sum(shape * v) for v in (1 + s, 1 - s))
        u = rng.random(len(x))
        phase = np.where(rng.random(len(x)) < (1 + q / half) / 2, np.interp(u, up, g), np.interp(u, down, g))
    else:
        phase = np.interp(rng.random(len(x)), np.cumsum(shape) / shape.sum(), g)
    t = (np.floor(F0 * q) + phase) / F0
    return np.round(t + 0.5 * per_s * F0 * t * t, 1)


for kind, per_s, n in (("steady", 0, 5000), ("light doubles", 0, 1000), ("one maximum grows, the other shrinks", 0, 1000), ("change of -9e-8 put in", -9e-8, 1000)):
    r = np.array([quick(copy(kind, per_s)) for _ in range(n)])
    print(f"{n} copies, {kind}: scatter of the period {r[:, 0].std():.5f}, change on average {r[:, 1].mean():.1e}, its scatter {r[:, 1].std():.2e}, "
          f"as large as the real one {(abs(r[:, 1]) >= abs(change[1])).sum()}, largest gain {r[:, 2].max():.1f}")
