"""chart.py OUT.webp: the distance check, and how bright the lights of the test and the 556 are. Needs matplotlib and Pillow."""
import csv
import io
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INK, SOFT, GRID, BLUE, ORANGE, GRAY, VIOLET = "#191919", "#666666", "#e3e3e3", "#257de0", "#f47230", "#b9b9b9", "#6a4ce2"
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
kinds = [r for r in read("kinds.csv") if r["kind"] != "smooth glow"]
known = [r for r in read("known.csv") if r["our_word"] in ("type Ia", "collapsed star")]


def distance(z, n=300):
    """redshift -> million light-years (Hubble constant 70, matter 0.3, flat)"""
    return sum(1 / (.3 * (1 + z * (k + .5) / n) ** 3 + .7) ** .5 for k in range(n)) * z / n * 299792.458 / 70 * 3.26156


plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 24, "axes.edgecolor": SOFT, "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": SOFT, "ytick.color": SOFT})
fig, (a, b) = plt.subplots(2, 1, figsize=(10.8, 17.2), gridspec_kw=dict(height_ratios=(1.25, 1), hspace=.36))

z = [k * .001 for k in range(0, 111)]
a.fill_between([distance(x) for x in z], [distance(max(0, x - .015)) for x in z], [distance(x + .015) for x in z], color="#ececec", lw=0)
a.plot([0, 1500], [0, 1500], color=SOFT, lw=2)
for kind, color, name, marker in (("type Ia", BLUE, "Looks like type Ia: 77 of 80 fit", "o"), ("collapsed star", ORANGE, "Looks like a collapsed star: 10 of 10 fit", "s")):
    q = [r for r in kinds if r["kind"] == kind and r["galaxy_redshift_measured"]]
    a.scatter([distance(float(r["galaxy_redshift_measured"])) for r in q], [distance(float(r["redshift_from_the_spectra"])) for r in q],
              s=190, color=color, edgecolor="white", lw=2, label=name, marker=marker, zorder=3)
a.set(xlim=(0, 1500), ylim=(0, 1500), xticks=(0, 500, 1000, 1500), yticks=(0, 500, 1000, 1500))
a.set_xticklabels(("0", "500", "1,000", "1,500"))
a.set_yticklabels(("0", "500", "1,000", "1,500"))
a.set_xlabel("Distance of the galaxy, measured by others\n(million light-years)")
a.set_ylabel("Distance from Gaia's small spectra")
a.set_title("Do the distances fit?", loc="left", fontsize=31, fontweight="bold", pad=18)
a.legend(loc="upper left", frameon=False, fontsize=23, handletextpad=.2, borderaxespad=.2)
a.text(1480, 60, "gray band: counts as a fit", ha="right", color=SOFT, fontsize=22)
a.grid(color=GRID, lw=1)
a.set_axisbelow(True)

steps = ((0, 17), (17, 18), (18, 18.5), (18.5, 19))
inside = lambda r, s: s[0] < float(r["brightest_G"]) <= s[1]
test = [sum(inside(r, s) for r in known) for s in steps]
good = [sum(inside(r, s) and r["known_kind"] == r["our_word"] for r in known) for s in steps]
ours = [sum(inside(r, s) for r in kinds) for s in steps]
for y, (n, g, m) in enumerate(zip(test, good, ours)):
    b.barh(y - .205, n, .38, color=GRAY)
    b.barh(y + .205, m, .38, color=VIOLET)
    b.text(n + 4, y - .205, f"{n}, of these {g} right", va="center", fontsize=22)
    b.text(m + 4, y + .205, str(m), va="center", fontsize=23, fontweight="bold")
b.barh(0, 0, color=GRAY, label="Known lights of the test that got a kind")
b.barh(0, 0, color=VIOLET, label="The 556 lights with a candidate kind")
b.set_yticks(range(4))
b.set_yticklabels(("brighter\nthan 17", "17 to 18", "18 to 18.5", "18.5 to 19\n(faintest)"))
b.set(xlim=(0, 300), ylim=(3.5, -1.35), xticks=(0, 100, 200, 300))
b.set_xlabel("Number of lights")
b.set_ylabel("Brightest moment (magnitude)")
b.set_title("The test lights are brighter", loc="left", fontsize=31, fontweight="bold", pad=18)
b.legend(loc="upper left", frameon=False, fontsize=23, borderaxespad=.2)
b.grid(axis="x", color=GRID, lw=1)
b.set_axisbelow(True)
b.tick_params(axis="y", length=0, pad=10)
for x in (a, b):
    x.spines[["top", "right"]].set_visible(False)
fig.subplots_adjust(left=.21, right=.95, top=.955, bottom=.065)
raw = io.BytesIO()
fig.savefig(raw, dpi=100, facecolor="white")
Image.open(raw).convert("RGB").save(sys.argv[1], quality=82, method=6)
print(sys.argv[1], os.path.getsize(sys.argv[1]) // 1000, "KB", test, good, ours)
