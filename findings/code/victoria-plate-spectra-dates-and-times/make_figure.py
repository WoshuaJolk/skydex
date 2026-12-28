"""Draws the figure from the two tables. Needs matplotlib and Pillow. Usage: make_figure.py out.webp"""
import csv, os, sys, io, datetime as dt
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(here, n), encoding="utf8")))
T = dt.datetime.fromisoformat; ex = {r["file"]: r["plate_list_start"] for r in rd("listed_times.csv")}; rows = rd("corrections.csv")
INK, MUT, BLUE, ORG = "#0b0b0b", "#52514e", "#2a78d6", "#eb6834"
plt.rcParams.update({"font.size": 13, "font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": MUT, "axes.edgecolor": "#c3c2b7"})
f, (a, b) = plt.subplots(2, 1, figsize=(9, 10.4), facecolor="#fcfcfb", gridspec_kw={"height_ratios": [1, 1.7], "hspace": .42})
p = [(T(r["listed_start"]), (T(r["listed_start"]) - T(r["corrected_start"])).total_seconds() / 86400) for r in rows if r["corrected_start"] and r["listed_start"] < "1931" and r["verdict"] != "other error"]
yr = lambda t: t.year + (t.timetuple().tm_yday - 1) / 365.25
for old, c in ((True, ORG), (False, BLUE)):
    q = [(yr(t), y) for t, y in p if (t.year < 1925) == old]; a.scatter(*zip(*q), s=34, color=c, alpha=.7, lw=0, zorder=3)
a.axvline(1925, color=MUT, lw=1, ls=(0, (4, 3))); a.text(1925.1, -.62, "January 1925: astronomers\nstart counting the day\nfrom midnight, not noon", color=MUT, va="center", fontsize=12)
a.set(ylim=(-1.3, .3), yticks=[-1, 0], xlim=(1917.7, 1931)); a.set_yticklabels(["one day early", "right day"]); a.set_title("The day: listed date against the corrected one", loc="left", fontsize=15, weight="bold")
q = [(float(r["exposure_min"]), (T(r["listed_start"]) - T(ex[r["file"]])).total_seconds() / 60) for r in rows if ex[r["file"]] and r["listed_start"] >= "1925"]
q = [(x, y) for x, y in q if x <= 300 and -60 < y < 200]
b.scatter(*zip(*q), s=16, color=BLUE, alpha=.45, lw=0, zorder=3); b.plot([0, 300], [0, 150], color=ORG, lw=2, zorder=2); b.axhline(0, color=MUT, lw=1, zorder=1)
b.text(212, 152, "half the exposure:\nthe listed time is the middle", ha="right", color=INK, fontsize=12); b.text(298, -5, "zero: the listed time is the start", ha="right", va="top", color=INK, fontsize=12)
b.set(xlim=(0, 300), ylim=(-60, 200), xlabel="Length of the exposure (minutes)", ylabel='Listed "start" minus the start in the\nobservatory\'s plate list (minutes)'); b.set_title("The time: how late the listed start is, plates from 1925 to 1971", loc="left", fontsize=15, weight="bold")
for x in (a, b): x.set_facecolor("#fcfcfb"); x.grid(color="#e1e0d9", lw=.8); x.set_axisbelow(True); [x.spines[s].set_visible(False) for s in ("top", "right")]
o = io.BytesIO(); f.savefig(o, dpi=120, bbox_inches="tight", pad_inches=.25); Image.open(o).convert("RGB").save(sys.argv[1], "WEBP", quality=84, method=6)
print("points", len(p), len(q))
