"""Rebuild the summary numbers and checks for the Harvard plate date corrections.

    python3 reproduce.py             offline checks on the attached tables
    python3 reproduce.py --live 40   also compare recorded times of 40 plates with today's DASCH DR7

Needs only the Python standard library.
"""
import csv, datetime as dt, json, math, os, random, re, sys, time, urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.starglass.cfa.harvard.edu/public/dasch/dr7/queryexps"


def load(name):
    with open(os.path.join(HERE, name), encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def when(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M")


def split(plate):
    m = re.fullmatch(r"([a-z]+)(\d+)", plate)
    return m[1], int(m[2])


def sun_altitude(t, lat, lon):
    n = (t - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400
    g = math.radians(357.528 + 0.9856003 * n)
    lam = math.radians(280.46 + 0.9856474 * n + 1.915 * math.sin(g) + 0.02 * math.sin(2 * g))
    eps = math.radians(23.439)
    dec = math.asin(math.sin(eps) * math.sin(lam))
    ra = math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))
    ha = math.radians(280.46062 + 360.98564737 * n + lon) - ra
    phi = math.radians(lat)
    return math.degrees(math.asin(math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(ha)))


rows = load("corrections.csv")
info = {(r["plate"], r["exposure"]): r for r in load("plates.csv")}
first = {}
for r in rows:
    r["t0"], r["t1"], r["h"] = when(r["recorded_start_ut"]), when(r["corrected_start_ut"]), float(r["shift_h"])
    assert abs((r["t1"] - r["t0"]).total_seconds() / 3600 - r["h"]) < 0.05, r
    first.setdefault(r["plate_id"], r)
plates = list(first.values())
print(f"{len(plates)} plates, {len(rows)} exposures, {len({r['batch'] for r in rows})} batches")
print("status:", dict(Counter(r["status"] for r in plates)))
print("own jacket read:", sum(r["own_jacket_read"] == "yes" for r in plates))
print("notes:", dict(Counter(r["note"] or "-" for r in plates)))
a = sorted(abs(r["h"]) for r in plates)
print(f"size of correction: median {a[len(a)//2]:g} h; under 20 h: {sum(x < 20 for x in a)};"
      f" 20 h to 40 d: {sum(20 <= x <= 960 for x in a)}; over 40 d: {sum(x > 960 for x in a)}")

# 1. plate numbers should run in date order
near = {}
for r in load("neighbours.csv"):
    s, n = split(r["plate"])
    near.setdefault(s, []).append((n, when(r["start"])))
for v in near.values():
    v.sort()


def misfit(plate, t):
    """Days outside the dates of the nearest unlisted plates (median of up to 3 on each side)."""
    s, n = split(plate)
    v = near.get(s, [])
    lo = sorted([x for k, x in v if k < n and n - k <= 200][-3:])
    hi = sorted([x for k, x in v if k > n and k - n <= 200][:3])
    if len(lo) < 3 or len(hi) < 3 or lo[1] > hi[1]:
        return None
    return max(0.0, (lo[1] - t).total_seconds(), (t - hi[1]).total_seconds()) / 86400


def order(sample, label):
    c = Counter()
    for r in sample:
        if r["note"].startswith("no time"):
            continue
        m = [misfit(r["plate_id"], t) for t in (r["t0"], r["t1"], r["t0"] - (r["t1"] - r["t0"]))]
        if None in m:
            continue
        c["n"] += 1
        for k, x in zip(("recorded", "corrected", "opposite"), m):
            c[k] += x <= 0.5
    print(f"order, {label}: in sequence as recorded {c['recorded']}, corrected {c['corrected']},"
          f" shifted the opposite way {c['opposite']}, of {c['n']}")


big = [r for r in plates if abs(r["h"]) >= 20]
order(big, "shifts of 20 h or more")
order([r for r in big if "plate order" not in r["evidence"]], "same, order not used as evidence")

# 2. the sky should be dark. Only shifts that are not whole days can change this.
c = Counter()
for r in plates:
    off = abs(r["h"]) % 24
    if r["note"] or min(off, 24 - off) < 1.5:
        continue
    p = info[(r["plate_id"], r["exposure"])]
    c["n"] += 1
    c["recorded"] += sun_altitude(r["t0"], float(p["lat"]), float(p["lon"])) < -12
    c["corrected"] += sun_altitude(r["t1"], float(p["lat"]), float(p["lon"])) < -12
print(f"Sun below -12 deg, hour corrections over 1.5 h: recorded {c['recorded']}, corrected {c['corrected']}, of {c['n']}")

# 3. independent corrections for the FA series
print("FA plates against harvard-fa-plate-times-1949-1954:", dict(Counter(r["comparison"] for r in load("fa_comparison.csv"))))
print("plates that passed the jacket check:", len(load("passed.csv")))

if "--live" in sys.argv:
    k = int(sys.argv[sys.argv.index("--live") + 1])
    random.seed(1)
    ok = bad = none = 0
    for r in random.sample([r for r in plates if info[(r["plate_id"], r["exposure"])]["ra"]], k):
        p = info[(r["plate_id"], r["exposure"])]
        q = urllib.request.Request(API, json.dumps({"ra_deg": float(p["ra"]), "dec_deg": float(p["dec"])}).encode(),
                                   {"Content-Type": "application/json", "User-Agent": "skydex-reproduce/1.0"})
        try:
            table = list(csv.DictReader(json.load(urllib.request.urlopen(q, timeout=60))))
        except OSError as e:
            print("  no answer:", r["plate_id"], e)
            none += 1
            continue
        s, n = split(r["plate_id"])
        hit = [x for x in table if x["series"] == s and int(x["platenum"]) == n and x["expnum"] == r["exposure"]]
        if not hit or not hit[0]["expdate"]:
            none += 1
            continue
        mid = dt.datetime.strptime(hit[0]["expdate"][:19], "%Y-%m-%dT%H:%M:%S")
        start = mid - dt.timedelta(minutes=float(hit[0]["exptime"] or 0) / 2)
        good = abs((start - r["t0"]).total_seconds()) < 120
        ok, bad = ok + good, bad + (not good)
        if not good:
            print("  differs:", r["plate_id"], start, r["t0"])
        time.sleep(0.3)
    print(f"live DASCH DR7: {ok} recorded times unchanged, {bad} differ, {none} not returned, of {k}")
