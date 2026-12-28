"""Offline check of the numbers in the entry. Python 3, no packages, no network."""
import csv, os, re, datetime as dt
from collections import Counter, defaultdict
from statistics import median
here = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(here, n), encoding="utf8")))
T = lambda s: dt.datetime.fromisoformat(s)
JD = lambda t: (t - dt.datetime(1858, 11, 17)).total_seconds() / 86400 + 2400000.5
mins = lambda a, b: (a - b).total_seconds() / 60
rows = rd("corrections.csv"); extra = {r["file"]: r for r in rd("listed_times.csv")}
key = lambda f: (f.split("_")[1], int(re.match(r"\d+", f.split("_")[2]).group()))
print("files", len(rows), "plates", len({key(r["file"]) for r in rows}))
for k, n in sorted(Counter((r["verdict"], r["status"]) for r in rows).items()): print("  ", k, n)

early = [r for r in rows if r["listed_start"] < "1925"]
print("\n1. DAY. Files before 1925:", len(early), Counter(r["verdict"] for r in early))
print("   evidence of the day-early ones:", Counter(r["evidence"].split(" (")[0] for r in early if r["verdict"] == "day early"))
pr = {int(r["plate"]): dt.datetime(1920, int(r["month"]), 1) + dt.timedelta(days=float(r["day_from_noon"]) - .5) for r in rd("nova_cygni_1920_printed.csv")}
d = [(key(r["file"])[1], mins(pr[key(r["file"])[1]], T(r["listed_start"])) / 1440) for r in early if key(r["file"])[1] in pr and r["target"] == "V476 Cyg"]
print("   Nova Cygni 1920: %d scans, printed minus listed %.3f to %.3f days" % (len(d), min(x for _, x in d), max(x for _, x in d)))

print("\n2. START OR MIDDLE (files from 1925, exposure over 10 min, with an observatory list entry)")
c = Counter()
for r in rows:
    ls, e = extra[r["file"]]["plate_list_start"], float(r["exposure_min"])
    if ls and r["listed_start"] >= "1925" and e > 10:
        x = mins(T(r["listed_start"]), T(ls)); c["half exposure late" if abs(x - e / 2) <= 2 else "same as list" if abs(x) <= 2 else "other"] += 1
print("  ", dict(c))
g = defaultdict(dict)
for r in rows:
    if r["listed_start"] >= "1925": g[key(r["file"])[0]].setdefault(key(r["file"])[1], (T(r["listed_start"]), float(r["exposure_min"])))
n = s = m = 0
for tel in g.values():
    for a in tel:
        for b in (a + 1, a + 2, a + 3):
            if b in tel:
                (ta, ea), (tb, eb) = tel[a], tel[b]; gap = mins(tb, ta)
                if min(ea, eb) > 10 and max(ea, eb) < 600 and 0 < gap < 1.6 * ea + 30:
                    n += 1; s += gap < ea - 2; m += gap < (ea + eb) / 2 - 2
                break
print("   neighbouring plates close in time: %d pairs; would overlap if listed time = start: %d, = middle: %d" % (n, s, m))

print("\n3. JULIAN DATE")
q = [mins(dt.datetime(1858, 11, 17) + dt.timedelta(days=float(extra[r["file"]]["jd"]) - 2400000.5), T(r["listed_start"])) - float(r["exposure_min"]) / 2 for r in rows]
print("   JD = listed time + half the exposure (within 1 min): %d of %d" % (sum(abs(x) < 1 for x in q), len(q)))
mid = [r for r in rows if r["verdict"] == "middle as start"]
late = [(float(extra[r["file"]]["jd"]) - JD(T(r["corrected_middle"]))) * 1440 for r in mid if r["corrected_middle"]]
print("   'middle as start' files: JD late by median %.1f min; more than 60 min in %d" % (median(late), sum(x > 60.5 for x in late)))
hj = [abs((float(extra[r["file"]]["hjd"]) - JD(T(r["corrected_middle"]))) * 1440) for r in mid if r["corrected_middle"] and extra[r["file"]]["hjd"]]
print("   their HJD is within 9 min (light travel time) of the corrected middle: %d of %d" % (sum(x < 9 for x in hj), len(hj)))
