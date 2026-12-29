"""Finds the rises in the attached samples again, works out the shares and the expected number of missed explosions,
and plants made-up explosions itself, in a simpler way than the search did.
Plain Python 3, no packages.   usage: python3 recount.py   (a few seconds)"""
import csv
import datetime as dt
import math
import os
import random
from bisect import bisect_left

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = (("ordinary", "0.6"), ("weak", "0.3"), ("very_weak", "0.05"))
# a rise must last this many days; practice years, from which the limits came
SATELLITES = {"Compton": (0, "1995-01-01", "1997-01-01"), "INTEGRAL": (40, "2012-01-01", "2014-01-10"), "Fermi": (0, "2015-01-01", "2017-01-01")}
A_CENTURY = 1.4  # type Ia supernovae in the Milky Way, Adams and others 2013


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def number(date):
    return dt.date.fromisoformat(date).toordinal()


def middle(v):
    v = sorted(v)
    return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2


def rises(days, rates, span):
    """For every sample: how far it lies above the middle of the samples 240 to 480 days before, or after, whichever gives more.
    Then the least rise of this sample and the next one (INTEGRAL: of all within 40 days)."""
    one, row = [], []
    for d, v in zip(days, rates):
        before = rates[bisect_left(days, d - 480):bisect_left(days, d - 239)]
        after = rates[bisect_left(days, d + 240):bisect_left(days, d + 481)]
        both = [v - middle(m) for m in (before, after) if len(m) >= 2]
        one.append(max(both) if both else None)
    for i, d in enumerate(days):
        j = i + 1
        while j < len(days) and days[j] - d < span:
            j += 1
        good = j < len(days) and days[j] - d <= 135 and None not in one[i:j + 1]
        row.append(min(one[i:j + 1]) if good else None)
    return one, row


def check(what, found, expected):
    print(("ok    " if found == expected else "WRONG ") + what + ": " + str(found))
    if found != expected:
        raise SystemExit("expected " + str(expected))


DATA, LIMIT = {}, {}
for r in read("samples.csv"):
    DATA.setdefault(r["satellite"], []).append(r)
    LIMIT[r["satellite"]] = float(r["limit"])
DAYS = {s: [number(r["date"]) for r in rows] for s, rows in DATA.items()}
RATES = {s: [float(r["counts_per_second"]) for r in rows] for s, rows in DATA.items()}

print("1. RISES in %d samples" % sum(len(r) for r in DATA.values()))
ROW = {}
for s, (span, first, last) in SATELLITES.items():
    ROW[s] = rises(DAYS[s], RATES[s], span)[1]
    use = [i for i, d in enumerate(DAYS[s]) if number(first) <= d < number(last)]
    one, row = rises([DAYS[s][i] for i in use], [RATES[s][i] for i in use], span)
    one = [x for x in one if x is not None]
    scatter = 1.4826 * middle([abs(x - middle(one)) for x in one])
    false_one = max(x for x in row if x is not None)
    print("  %-8s %3d samples, %s to %s" % (s, len(DAYS[s]), DATA[s][0]["date"], DATA[s][-1]["date"]))
    print("           limit from the practice years: 5 times the scatter %.0f, 1.5 times the largest false rise %.0f; used: %.0f" % (5 * scatter, 1.5 * false_one, LIMIT[s]))
    above = [DATA[s][i]["date"] for i, x in enumerate(ROW[s]) if x is not None and x >= LIMIT[s]]
    check("above the limit twice in a row, " + s, above, ["1997-08-18", "1997-10-17", "1997-12-16"] if s == "Compton" else [])
    print("           largest rise in a row: %.2f of the limit" % (max(x for x in ROW[s] if x is not None) / LIMIT[s]))

print("  an ordinary supernova at the center of the Milky Way at its brightest, against the limit:", ", ".join("%s %.0f times" % (s, max(float(r[s.lower()]) for r in read("glow.csv")) * cm2 / LIMIT[s]) for s, cm2 in (("Compton", 2025), ("INTEGRAL", 1950), ("Fermi", 98))))

print("\n2. THE RISE OF 1997")
for r in read("compton-1997-detectors.csv"):
    v = [int(r["detector_%d" % j]) for j in range(8)]
    print("  %s: all eight detectors rose, the least by %.2f of the most" % (r["date"], min(v) / max(v)))
orbit = {r["date"]: int(r["altitude_km"]) for r in read("compton-orbit.csv")}
print("  height of the orbit: %d km on 19 February 1997, %d km on 19 June 1997" % (orbit["1997-02-19"], orbit["1997-06-19"]))

print("\n3. SHARE OF EXPLOSIONS THAT WOULD HAVE BEEN NOTICED (from the attached count, the lower of two pictures of the Milky Way)")
HALF = [{k: float(v) for k, v in r.items()} for r in read("noticed-by-half-year.csv")]


def share(rows, kind):
    years = sum(r["to"] - r["from"] for r in rows)
    return min(sum((r["to"] - r["from"]) * (r["run_1_%s_%s" % (kind, p)] + r["run_2_%s_%s" % (kind, p)]) / 2 for r in rows) / years for p in "AB")


def between(a, b):
    return [r for r in HALF if r["from"] >= a - 0.01 and r["to"] <= b + 0.01]


for name, a, b, expected in (("December 1989 to June 1990", 1989.92, 1990.5, [85, 70, 13]), ("July 1990 to December 1999", 1990.5, 2000, [100, 100, 94]), ("January 2000 to December 2001", 2000, 2002, [4, 3, 0]),
                             ("January to June 2002", 2002, 2002.5, [39, 18, 2]), ("July 2002 to December 2003", 2002.5, 2004, [94, 80, 15]), ("2004 to June 2026", 2004, 2026.5, [99, 93, 35])):
    found = [100 * share(between(a, b), k) for k, _ in KINDS]
    check("%-30s %5.1f ordinary, %5.1f weak, %5.1f very weak of 100; the entry's table" % ((name,) + tuple(found)), [e for f, e in zip(found, expected) if abs(f - e) <= 0.6], expected)
gap, judged = between(2000, 2002.5), between(1989.92, 2026.5)
outside = [r for r in judged if r not in gap]
length = lambda rows: sum(r["to"] - r["from"] for r in rows)
print("  July to December 2026, too early to judge: %.0f of 100 ordinary ones" % (100 * share(between(2026.5, 2027), "ordinary")))
print("  years judged %.1f, without the gap %.1f" % (length(judged), length(outside)))
print("  ordinary ones without the gap: %.0f of 100; in the gap: %.0f of 100" % (100 * share(outside, "ordinary"), 100 * share(gap, "ordinary")))
for kind, suns in KINDS:
    missed = lambda rows: A_CENTURY / 100 * length(rows) * (1 - share(rows, kind))
    print("  expected number missed at %.1f a century, %-9s: %.3f, without the gap %.3f (mark for ordinary and weak: below 0.02)" % (A_CENTURY, kind.replace("_", " "), missed(judged), missed(outside)))
print("  chance of an explosion in the gap: 1 in %.0f" % (100 / (A_CENTURY * length(gap))))

print("\n4. OUR OWN SIMPLE COUNT, 200 made-up explosions for each period, kind and picture")
print("   simpler than the search: one mean area for each detector and direction, no shadow of the Earth, light added to the finished samples")
GLOW = {}
for r in read("glow.csv"):
    for s in SATELLITES:
        GLOW.setdefault((r["suns_of_nickel"], s), []).append((float(r["day"]), math.log(max(float(r[s.lower()]), 1e-5))))


def glow(suns, s, age):
    "counts per second and cm2 at 8.5 kiloparsecs"
    t = GLOW[suns, s]
    if not 10 < age < 1000:
        return 0.0
    i = next(k for k in range(1, len(t)) if t[k][0] >= age)
    (a, x), (b, y) = t[i - 1], t[i]
    return math.exp(x + (y - x) * (age - a) / (b - a))


def distance(R, picture):
    "kiloparsecs from the Sun. A: thin disk and a bulge; B: wide disk"
    while True:
        if picture == "A" and R.random() < 0.15:
            r, z = 0.7 * R.gammavariate(2, 1), R.uniform(-1, 1)
            p, flat = R.uniform(0, 2 * math.pi), math.sqrt(1 - z * z)
            x, y, z = r * flat * math.cos(p) - 8.2, r * flat * math.sin(p), r * z
        else:
            wide, high = (2.6, 0.3) if picture == "A" else (3.5, 0.5)
            r, p = R.gammavariate(2, wide), R.uniform(0, 2 * math.pi)
            x, y, z = r * math.cos(p) - 8.2, r * math.sin(p), R.choice((-1, 1)) * R.expovariate(1 / high)
        return math.sqrt(x * x + y * y + z * z)


def area(R, s):
    "cm2 of the brightest detector for a direction by lot"
    u = [R.gauss(0, 1) for _ in range(3)]
    n = math.sqrt(sum(x * x for x in u))
    if s == "Compton":
        return 2025 * sum(abs(x) for x in u) / n / math.sqrt(3)
    if s == "Fermi":
        return 98.0
    return 1950.0 if u[2] / n > 0.7071 else 1680.0 if u[2] / n < -0.5 else 5080.0


def noticed(R, day, suns, d):
    for s, (span, _, _) in SATELLITES.items():
        lo, hi = bisect_left(DAYS[s], day - 520), bisect_left(DAYS[s], day + 1500)
        days = DAYS[s][lo:hi]
        if not days:
            continue
        a = area(R, s) * (8.5 / d) ** 2
        light = [a * glow(suns, s, t - day) for t in days]
        if max(light) < 0.2 * LIMIT[s] * 0.5:
            continue
        row = rises(days, [v + x for v, x in zip(RATES[s][lo:hi], light)], span)[1]
        if any(x is not None and x >= LIMIT[s] and not (q is not None and q >= LIMIT[s]) for x, q in zip(row, ROW[s][lo:hi])):
            return True
    return False


R = random.Random(11)
to_day = lambda y: dt.date(int(y), 1, 1).toordinal() + (y % 1) * 365.25
print("   %-32s %s" % ("of 100: this count (the search)", "   ".join("%-12s" % k.replace("_", " ") for k, _ in KINDS)))
for name, a, b in (("December 1989 to June 1990", 1989.92, 1990.5), ("July 1990 to December 1999", 1990.5, 2000), ("January 2000 to December 2001", 2000, 2002), ("January to June 2002", 2002, 2002.5), ("July 2002 to December 2003", 2002.5, 2004), ("2004 to June 2026", 2004, 2026.5)):
    line = []
    for kind, suns in KINDS:
        got = [sum(noticed(R, R.uniform(to_day(a), to_day(b)), suns, distance(R, p)) for _ in range(200)) / 2 for p in "AB"]
        line.append("%-12s" % ("%3.0f (%.0f)" % (min(got), 100 * share(between(a, b), kind))))
    print("   %-32s %s" % (name, "   ".join(line)), flush=True)
