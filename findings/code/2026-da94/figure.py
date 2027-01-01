"""Path of 2026 DA94 seen from above the plane of the planets.   python3 figure.py OUT.webp   (needs matplotlib and Pillow too)"""
import csv, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from astropy.time import Time
from orbit import EPOCH, EPS, fit, state, system

ROT = np.array([[1, 0, 0], [0, np.cos(EPS), np.sin(EPS)], [0, -np.sin(EPS), np.cos(EPS)]])
rows = np.array([[float(r[k]) for k in ("mjd_utc", "ra_deg", "dec_deg")] for r in csv.DictReader(open("rows.csv"))])
z = fit(rows)[0]
days_of = lambda year: Time(year, format="jyear").mjd - EPOCH


def track(first, last, body=None, step=10.0):
    """ecliptic x, y, z from the Sun; body = index of a planet, None = the comet"""
    s, out = system(z), []
    for t in np.arange(days_of(first), days_of(last) + 1, step):
        s.integrate(t)
        p, c = s.particles[9 if body is None else body], s.particles[0]
        out.append(ROT @ [p.x - c.x, p.y - c.y, p.z - c.z])
    return np.array(out).T


plt.rcParams.update({"font.family": ["Helvetica Neue", "DejaVu Sans"], "font.size": 14, "text.color": "#1f1e1b"})
fig, ax = plt.subplots(figsize=(9, 7.6))
PERI = 2027.457
for name, k, period in (("Jupiter", 5, 11.87), ("Saturn", 6, 29.5), ("Uranus", 7, 84.1)):
    x, y, _ = track(PERI, PERI + period, k, 20.0)
    ax.plot(x, y, c="#b5b2a8", lw=1.3)
    ax.plot(x[0], y[0], "o", c="#77746a", ms=8)
    ax.annotate(name, (x[0], y[0]), (-10, 8) if k == 6 else (11, 2), ha="right" if k == 6 else "left",
                textcoords="offset points", color="#6f6c62")
ax.plot(0, 0, "o", c="#e0a800", ms=12)
ax.annotate("Sun", (0, 0), (0, 11), textcoords="offset points", ha="center")
for first, last, color in ((2014, PERI, "#2a78d6"), (PERI, 2041, "#d2571f")):
    x, y, _ = track(first, last)
    ax.plot(x, y, c=color, lw=3)
    k = -1 if first == PERI else 200
    ax.annotate("", (x[k], y[k]), (x[k - 12], y[k - 12]),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=3, mutation_scale=24))
for year in (2015, 2018, 2021, 2024, 2030, 2033, 2036, 2039):
    x, y, _ = track(year, year)
    ax.plot(x, y, "o", c="white", mec="#2a78d6" if year < PERI else "#d2571f", mew=2, ms=7)
    ax.annotate(str(year), (x[0], y[0]), (10, 8) if year < PERI else (11, -12), textcoords="offset points", fontsize=13)
x, y, _ = track(PERI, PERI)
ax.plot(x, y, "o", c="#1f1e1b", ms=8, zorder=5)
ax.annotate("closest to the Sun\n16 June 2027, 4.30 au", (x[0], y[0]), (0, -75), textcoords="offset points", ha="center",
            arrowprops=dict(arrowstyle="-", color="#1f1e1b"))
ax.set_aspect("equal")
ax.set_ylim(-20.5, 20.5)
ax.axis("off")
fig.tight_layout()
fig.savefig(sys.argv[1], dpi=130, pil_kwargs=dict(quality=88))
