"""Counts the numbers of the follow-up again. Plain Python, no network.
Needs atlas_nights.csv (this folder) and the page's own lightcurve.csv. With the word "write" it also writes timing.csv."""
import csv
import datetime
import math
import os
import sys
from statistics import mean, median

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "star-vanishing-every-six-months-since-2020-hendrik"
STAR = "ZTF20aawxqzw"
CLOCK, MIDDLE = 182.3, 61533.0  # the page's period in days and its next middle, 8 May 2027


def day(mjd):
    return datetime.date(1858, 11, 17) + datetime.timedelta(math.floor(mjd))


nights = {}
for r in csv.DictReader(open(os.path.join(HERE, "atlas_nights.csv"))):
    nights.setdefault(r["star"], []).append((int(r["mjd_night"]), float(r["flux"]), float(r["error"])))
beside = [s for s in nights if s != STAR]


def average(star, first, last):
    """Weighted mean from night to night; the error grows if the nights scatter more than their errors say."""
    z = [n for n in nights[star] if first <= n[0] <= last]
    w = [e ** -2 for _, _, e in z]
    m = sum(a * f for a, (_, f, _) in zip(w, z)) / sum(w)
    e = sum(w) ** -0.5
    if len(z) > 3:
        e *= max(1, math.sqrt(sum(((f - m) / s) ** 2 for _, f, s in z) / (len(z) - 1)))
    return m, e, len(z), z[0][0], z[-1][0]


def share(star, first, last, normal):
    m, e, n, a, b = average(star, first, last)
    m0, e0 = average(star, *normal)[:2]
    return m / m0, math.hypot(e, m / m0 * e0) / m0, n, a, b


NORMAL, SUMMER = (60863, 60904), (61192, 61259)  # July and August 2025; June to 7 August 2026
print("1 = light in July and August 2025.", len(beside), "stars beside it")
for name, a, b in (
    ("known to be dark, spring 2025", 60770, 60811),
    ("spring 2026", 61130, 61134),
    ("20 days around 8 May 2026", 61149, 61187),
    ("autumn 2026", 61280, 61315),
    ("20 days around 6 November 2026", 61331, 61370),
    ("June to early August 2026", *SUMMER),
    ("November 2025 to 2 January 2026", 60986, 61042),
):
    x, e, n, first, last = share(STAR, a, b, NORMAL)
    others = [share(s, a, b, NORMAL)[0] for s in beside]
    print(f"  {name:32} {day(first)} to {day(last)}: {x:.2f} +- {e:.2f} ({n} nights) | beside it: middle {median(others):.2f}, lowest {min(others):.2f}")
x, e = share(STAR, 61331, 61370, SUMMER)[:2]
print(f"  November 2026 against June to August 2026: {x:.2f} +- {e:.2f}")

table = [(float(r["mjd"]), float(r["fraction_of_normal"])) for r in csv.DictReader(open(os.path.join(HERE, "..", "..", "..", "..", "code", PAGE, "lightcurve.csv")))
         if r["source"].startswith("ZTF") and r["fraction_of_normal"] and float(r["mjd"]) > 58900]
print(f"  the page's table, 7 July to 17 August 2025: {mean(f for m, f in table if 60863 <= m < 60905):.2f} of its normal light")


def edges(scale=1.0):
    """For every dimming: last night at 0.6 or more, first and last night below 0.5, next night at 0.6 or more.
    ATLAS from September 2025 on, only nights with an error up to 0.2 that lie at least one error from 0.5."""
    m0 = average(STAR, *NORMAL)[0]
    atlas = [(m + 0.5, f / m0 * scale) for m, f, e in nights[STAR] if m > 60900 and e / m0 <= 0.2 and abs(f / m0 * scale - 0.5) >= e / m0]
    light, out = sorted(table + atlas), []
    for n in range(-14, 0):
        mid = MIDDLE + CLOCK * n
        dark = [m - mid for m, f in light if abs(m - mid) < 91 and f < 0.5]
        before = [m - mid for m, f in light if f >= 0.6 and -120 < m - mid < dark[0]]
        after = [m - mid for m, f in light if f >= 0.6 and dark[-1] < m - mid < 91]
        out.append((n, before[-1] if before else None, dark[0], dark[-1], after[0] if after else None))
    return out


def line(points):
    """Straight line through (dimming, earliest, latest); every edge is taken as uncertain by at least 3 days."""
    z = [(n, (a + b) / 2, 1 / ((b - a) ** 2 / 12 + 9)) for n, a, b in points]
    s, sx, sy = sum(w for _, _, w in z), sum(w * n for n, _, w in z), sum(w * y for _, y, w in z)
    sxx, sxy = sum(w * n * n for n, _, w in z), sum(w * n * y for n, y, w in z)
    d = s * sxx - sx * sx
    k, h = (s * sxy - sx * sy) / d, (sxx * sy - sx * sxy) / d
    f = max(1, math.sqrt(sum(w * (y - k * n - h) ** 2 for n, y, w in z) / (len(z) - 2)))
    return CLOCK + k, f * math.sqrt(s / d), lambda n: (k * n + h, f * math.hypot(math.sqrt((s * n * n - 2 * sx * n + sxx) / d), 4))


E = edges()
show = lambda x: "?" if x is None else f"{x:+.0f}"
print("\nDays from the page's clock: bright until, dark from, dark until, bright from")
for n, *v in E:
    print("  middle", day(MIDDLE + CLOCK * n), *(f"{show(x):>5}" for x in v))
drift = max(abs(p - q) for a, b in zip(E, edges(0.92)) for p, q in zip(a[1:], b[1:]) if p is not None and q is not None)
print(f"  with ATLAS times 0.92 no edge moves by more than {drift:.0f} days")

starts = [(n, a, b) for n, a, b, _, _ in E if a is not None]
ends = [(n, a, b) for n, _, _, a, b in E if b is not None]
print("\nBeginnings on a straight line")
for name, use, ask in (
    ("November 2021 to spring 2025", [p for p in starts if -11 <= p[0] <= -4], (-3, -1)),
    ("all up to spring 2025", [p for p in starts if p[0] <= -4], (-3, -1)),
    ("all since November 2021", [p for p in starts if p[0] >= -11], (0,)),
    ("all", starts, (0,)),
):
    k, e, at = line(use)
    print(f"  {name} ({len(use)}): every {k:.1f} +- {e:.1f} days;", "; ".join(f"next to {day(MIDDLE + CLOCK * n)}: day {at(n)[0]:+.0f} +- {at(n)[1]:.0f}, {day(MIDDLE + CLOCK * n + at(n)[0])}" for n in ask))
print("  other first dimmings, November 2020 left out:", ", ".join(f"{day(MIDDLE + CLOCK * f):%b %Y} gives {day(MIDDLE + line([p for p in starts if p[0] >= f])[2](0)[0])}" for f in range(-12, -6)))
print("Ends on a straight line")
for name, use in (("up to November 2024", [p for p in ends if -12 <= p[0] <= -5]), ("since November 2024", [p for p in ends if p[0] >= -5])):
    k, e, _ = line(use)
    print(f"  {name} ({len(use)}): every {k:.1f} +- {e:.1f} days")

if "write" in sys.argv:
    with open(os.path.join(HERE, "timing.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("page_middle,year,edge,not_before_day,not_after_day,not_before,not_after,day,plus_minus,telescope".split(","))
        for n, *v in E:
            mid = MIDDLE + CLOCK * n
            for edge, a, b in (("Light falls below half", v[0], v[1]), ("Light is back", v[2], v[3])):
                full = a is not None and b is not None
                w.writerow([day(mid), f"{2027 + (mid - 61406) / 365.25:.2f}", edge, *(("" if x is None else f"{x:.1f}") for x in (a, b)), *(("" if x is None else day(mid + x)) for x in (a, b)),
                            f"{(a + b) / 2:.1f}" if full else "", f"{(b - a) / 2:.1f}" if full else "", "ZTF (the page's table)" if n < -3 else "ZTF and ATLAS" if n == -3 else "ATLAS"])
