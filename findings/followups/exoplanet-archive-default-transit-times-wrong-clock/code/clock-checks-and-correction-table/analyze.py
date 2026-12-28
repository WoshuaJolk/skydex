#!/usr/bin/env python3
"""Recomputes the numbers of this follow-up from the CSV files beside it, checks the correction table, draws the figure.
Usage: python3 analyze.py [figure.webp] [--live]    (--live also compares the table with today's NASA Exoplanet Archive)
Needs numpy; matplotlib and pillow for the figure."""
import csv, io, os, sys, urllib.parse, urllib.request
from collections import Counter
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), encoding="utf-8")))
num = lambda x: float(x) if x not in ("", None) else float("nan")


def tdb_minus_utc(jd):
    """Seconds: 32.184 plus the leap seconds in force."""
    return 32.184 + 32 + sum(jd >= t for t in (2453736.5, 2454832.5, 2456109.5, 2457204.5, 2457754.5))


def mean(x, e):
    w = np.asarray(e, float) ** -2.0
    return float(np.sum(w * np.asarray(x)) / w.sum()), float(w.sum() ** -.5)


# 1. exposure logs
lc = [r for r in read("light_curve_clocks.csv") if r["archive"].startswith("Las Cumbres")]
utc, tdb = ([r for r in lc if r["clock"] == c] for c in ("UTC", "TDB"))
n = sum(num(r["exposures_matched"]) for r in lc); m = sum(num(r["exposures_in_table"]) for r in lc)
print(f"Las Cumbres light curves: {len(lc)} of {len({r['planet'] for r in lc})} planets, {n:.0f} of {m:.0f} exposures matched")
for name, g in (("UTC", utc), ("TDB", tdb)):
    o = [num(r["offset_s"]) for r in g]; print(f"  on {name}: {len(g)}, true minus printed time {min(o):.1f} to {max(o):.1f} s")
print(f"  last UTC night before the switch: JD {sorted(num(r['night_jd']) for r in utc)[-2]:.0f}, first TDB night: {min(num(r['night_jd']) for r in tdb):.0f}; later UTC night: {max(num(r['night_jd']) for r in utc):.0f}")

# 2. the planets tested again
p = read("planets_retested.csv")
inferred = [r for r in p if r["entry_said"].startswith("inferred")]; stated = [r for r in p if r["entry_said"] == "stated in the paper"]
print(f"inferred in the entry: {len(inferred)}", dict(Counter(r["now"] for r in inferred)))
print(f"paper says UTC: {len(stated)}", dict(Counter(r["now"] for r in stated)))
for s in ("already TDB", "mixed clocks"): print(f"  {s}:", ", ".join(f"{r['planet']} {num(r['shift_s']):.0f} s" for r in stated if r["now"] == s))
g = [r for r in p if r["now"] == "open" and r["refit_offset_s"] and num(r["refit_err_s"]) > 0 and abs(num(r["refit_offset_s"]) - 66.2) < 3 * num(r["refit_err_s"])]
a, e = mean([num(r["refit_offset_s"]) for r in g], [num(r["refit_err_s"]) for r in g])
print(f"  still open, refits of the same Kepler quarters together: {a:.0f} +- {e:.0f} s ({len(g)} planets; left out as off for another reason: {[r['planet'] for r in p if r['now'] == 'open' and r['refit_offset_s'] and r not in g]})")

# 3. Rowe et al. 2014 and Marcy et al. 2014
f = read("rowe_marcy_planets.csv")
for s in ("Rowe et al. 2014", "Marcy et al. 2014"):
    g = [r for r in f if r["source"] == s]; one = [r for r in g if r["verdict"] == "confirmed UTC"]; either = [r for r in g if "confirmed UTC" in (r["verdict"], r["verdict_star"])]
    print(f"{s}: {len(g)} default planets, UTC confirmed for {len(one)} alone and {len(either)} with the other planets of the star; on the right clock: {sum('cleared' in (r['verdict'], r['verdict_star']) for r in g)}")

# 4. the correction table
t = read("archive_corrections.csv"); old = read("q1_q8_table_rows.csv")
bad = 0
for r in t:
    T, new, s = num(r["pl_tranmid"]), num(r["new_pl_tranmid"]), num(r["shift_s"])
    if r["status"].startswith("UTC") and r["default_flag"] == "1" and abs(s - tdb_minus_utc(T)) > .2: bad += 1
    if r["status"] == "open" and new == new: bad += 1
    if r["status"] != "open" and new == new and s == s and abs((new - T) * 86400 - s) > max(1.0, 2e-6 * abs(s)): bad += 1; print("  check:", r["pl_name"], (new - T) * 86400, s)
bad += sum(abs((num(r["new_pl_tranmid"]) - num(r["pl_tranmid"])) * 86400 - 66.184) > .2 for r in old)
bad += len(t) - len({(r["pl_name"], r["bibcode"], r["pl_tranmid"]) for r in t})
for flag, name in (("1", "default rows"), ("0", "other rows")): print(f"{name}:", dict(Counter(r["status"] for r in t if r["default_flag"] == flag)))
print(f"rows of the old Q1-Q8 candidate table: {len(old)}; arithmetic or consistency problems: {bad}")
if "--live" in sys.argv:
    q = "select pl_name,pl_tranmid,pl_tsystemref from ps where pl_tranmid is not null"
    now = {(r["pl_name"], round(num(r["pl_tranmid"]), 6)) for r in csv.DictReader(io.StringIO(urllib.request.urlopen("https://exoplanetarchive.ipac.caltech.edu/TAP/sync?" + urllib.parse.urlencode(dict(query=q, format="csv")), timeout=100).read().decode()))}
    gone = [r["pl_name"] for r in t + old if (r["pl_name"], round(num(r["pl_tranmid"]), 6)) not in now]
    print(f"rows no longer in the archive as listed: {len(gone)}", gone[:10])


# 5. figure
def figure(path):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image
    BG, INK, MUTE = "#0d1017", "#efefef", "#9c9c9c"; BLUE, ORANGE, AQUA, GREY = "#338ced", "#e76624", "#00a888", "#5b6373"
    plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "text.color": INK, "figure.facecolor": BG, "axes.facecolor": BG})
    fig = plt.figure(figsize=(12, 10.4), dpi=100)
    T = lambda x, y, s, size=12, color=INK, **k: fig.text(x / 1200, 1 - y / 1040, s, fontsize=size, color=color, va="center", **k)
    T(40, 44, "Same team, same telescopes, two clocks", 20.5, weight="bold")
    T(40, 76, f"Each dot is one published light curve ({len(lc)} in all): its printed times against the telescope's own exposure log", 13, MUTE)
    ax = fig.add_axes([.085, .47, .875, .41]); yr = lambda r: 2000 + (num(r["night_jd"]) - 2451544.5) / 365.25
    ax.set_xlim(2014.45, 2018.4); ax.set_ylim(-9, 80)
    for y in (0, 20, 40, 60): ax.axhline(y, color="#1d222c", lw=1, zorder=0)
    ax.axvline(2000 + (2457265 - 2451544.5) / 365.25, ymax=.87, color=GREY, lw=1.2, ls=(0, (4, 4)), zorder=1)
    ax.scatter([yr(r) for r in utc], [num(r["offset_s"]) for r in utc], s=78, color=BLUE, edgecolor=BG, linewidth=1.2, zorder=3)
    ax.scatter([yr(r) for r in tdb], [num(r["offset_s"]) for r in tdb], s=78, color=ORANGE, edgecolor=BG, linewidth=1.2, zorder=3)
    ax.text(2014.52, 75, f"printed in UTC, as the papers say: {len(utc)}", fontsize=13); ax.text(2015.78, 8, f"printed in TDB, although the papers say UTC: {len(tdb)}", fontsize=13)
    ax.text(2015.69, 40, "switch between two nights\nat the end of August 2015", fontsize=12, color=MUTE, va="center", linespacing=1.4)
    late = max(utc, key=lambda r: num(r["night_jd"])); ax.annotate("one later exception (HATS-53)", (yr(late), num(late["offset_s"])), xytext=(16, 0), textcoords="offset points", fontsize=12, color=MUTE, va="center")
    ax.set_ylabel("true minus printed time (s)", fontsize=12.5, color=MUTE); ax.set_xticks([2015, 2016, 2017, 2018]); ax.set_yticks([0, 20, 40, 60])
    ax.tick_params(colors=MUTE, labelsize=12, length=0)
    for s in ax.spines.values(): s.set_visible(False)
    T(40, 622, "What became of the listed times we had not measured", 17, weight="bold")
    bx = fig.add_axes([0, 0, 1, 1]); bx.set_xlim(0, 1200); bx.set_ylim(1040, 0); bx.axis("off"); bx.patch.set_alpha(0)
    rows = [("Inferred from the date\nof the paper or similar", inferred), ("Paper says UTC", stated)]
    kinds = [("UTC shown or copied from a UTC table", ("UTC, confirmed", "UTC, copied"), BLUE), ("two clocks mixed", ("mixed clocks",), AQUA), ("already TDB", ("already TDB",), ORANGE), ("still open", ("open",), GREY)]
    x0 = 44
    for lab, _, col in kinds:
        bx.scatter([x0 + 6], [662], s=90, color=col); bx.text(x0 + 22, 662, lab, fontsize=12.5, va="center"); x0 += 58 + 8.2 * len(lab)
    for k, (lab, g) in enumerate(rows):
        y = 730 + 118 * k; bx.text(44, y + 18, lab, fontsize=13.5, va="center", linespacing=1.4); bx.text(44, y + (58 if "\n" in lab else 44), f"{len(g)} planets", fontsize=11.5, color=MUTE, va="center")
        i = 0
        for _, names, col in kinds:
            c = [r for r in g if r["now"] in names]
            if not c: continue
            X = [270 + 31 * ((i + j) // 2) for j in range(len(c))]; Y = [y + 6 + 30 * ((i + j) % 2) for j in range(len(c))]
            bx.scatter(X, Y, s=330, color=col); bx.text(X[0] - 11, y - 22, f"{len(c)}", fontsize=14, weight="bold", va="center"); i += len(c) + len(c) % 2
    T(40, 988, "TDB, the clock transit times are meant to use, ran 67 to 69 s ahead of UTC in these years.", 12, MUTE)
    fig.canvas.draw(); im = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy()); im.save(path, lossless=True, method=6); plt.close(fig)


paths = [a for a in sys.argv[1:] if not a.startswith("--")]
if paths: figure(paths[0])
