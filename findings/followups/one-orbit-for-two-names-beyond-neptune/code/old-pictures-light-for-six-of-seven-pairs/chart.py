"""Draws the picture (needs matplotlib and pillow):  python3 chart.py OUT.webp"""
import csv, importlib.util, os, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ENTRY = os.path.join(HERE, *[".."] * 4, "code", "one-orbit-for-two-names-beyond-neptune"); s = importlib.util.spec_from_file_location("entry", os.path.join(ENTRY, "check.py")); entry = importlib.util.module_from_spec(s); s.loader.exec_module(entry)
O = {(r["first"], r["second"], r["orbit"]): r for r in csv.DictReader(open(HERE + "/orbits.csv"))}; G = {}
for r in csv.DictReader(open(HERE + "/lights.csv")): G.setdefault((r["first"], r["second"]), []).append(dict(r, error=1))
far = lambda pair, kind: max(entry.misses(O[(*pair, kind)], G[pair])); rows = [(t, [p for p in G if p[0] in names]) for t, names in (("Light in the circle, pairs known before us", ("2015 FF490", "2016 FR203", "2003 GM53")), ("Light in the circle, our candidates", ("2016 FY59", "2011 KW48", "2011 HL103")), ("No light in the circle: off the list", ("2015 KY178",)))]
INK, SOFT, BLUE, ORANGE, BAND = "#1f2d29", "#50605b", "#1b6fc2", "#c85a20", "#dde8f4"; plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "DejaVu Sans"]
fig = plt.figure(figsize=(9, 9), dpi=100, facecolor="#fbfdfa"); ax = fig.add_axes([.47, .2, .495, .645]); ax.set_facecolor("#fbfdfa"); ax.set_xscale("log"); ax.set_xlim(.1, 3000); y = 0; left = lambda y, t, **k: ax.text(-.895, y, t, transform=ax.get_yaxis_transform(), color=INK, va="center", **k)
for title, pairs in rows:
    left(y - .05, title, fontsize=19, fontweight="bold", bbox=dict(fc="#fbfdfa", ec="none", pad=2), zorder=5); y += 1
    for p in pairs:
        circle, both, alone = float(G[p][0]["circle_arcsec"]), far(p, "both"), [far(p, k) for k in ("first", "second")]; off = both > circle
        ax.barh(y, circle - .1, left=.1, height=.56, color=BAND, zorder=1); ax.plot(alone, [y, y], "o", ms=12, mfc="#fbfdfa", mec=SOFT, mew=2, zorder=3); ax.plot([both], [y], "o", ms=13, color=ORANGE if off else BLUE, mec="#fbfdfa", mew=2, zorder=4); left(y, "%s + %s" % p, fontsize=17); y += 1
    y += .45
ax.set_ylim(y - .5, -.6); ax.set_yticks([]); ax.set_xticks([.1, 1, 10, 100, 1000]); ax.set_xticklabels(["0.1", "1", "10", "100", "1,000"]); ax.minorticks_off(); ax.tick_params(axis="x", labelsize=16, colors=SOFT, length=0); [s.set_visible(False) for s in ax.spines.values()]; ax.grid(axis="x", color="#e3ece7", lw=1, zorder=0); ax.set_axisbelow(True)
fig.text(.027, .945, "Only the two names together lead to the light", fontsize=22, fontweight="bold", color=INK); fig.text(.027, .893, "Distance of the light from the foretold place, in arcseconds", fontsize=17, color=SOFT)
for y, t in ((.115, "Filled: foretold from both names. Open: from one name alone."), (.072, "Light bar: the circle in which the light had to be."), (.029, "Each step to the right is ten times as far.")): fig.text(.027, y, t, fontsize=17, color=SOFT)
png = sys.argv[1] + ".png"; fig.savefig(png); Image.open(png).convert("RGB").save(sys.argv[1], quality=88, method=6); os.remove(png); print(os.path.getsize(sys.argv[1]), "bytes")
