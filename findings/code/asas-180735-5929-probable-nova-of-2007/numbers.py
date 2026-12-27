"""Works out the numbers quoted in this entry again, and predicts eclipses.

Standard Python only, no network.

    python3 numbers.py               the numbers of the entry
    python3 numbers.py 2027-07-01    also the eclipses that begin that day (UTC, as seen from Earth)
"""
import csv
import datetime as dt
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T0, T0_ERR = 2457862.71868, 0.00058          # middle of an eclipse, BJD (TCB), Gaia and TESS together
P, P_ERR = 0.144849117, 0.000000031          # days
RA, DEC = 271.897292, -59.489194


def mean(x):
    return sum(x) / len(x)


def median(x):
    x, n = sorted(x), len(x)
    return (x[(n - 1) // 2] + x[n // 2]) / 2


def scatter(x):
    return math.sqrt(mean([(v - mean(x)) ** 2 for v in x]))


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def phase(t, period=P):
    x = (t - T0) / period
    return x - math.floor(x + 0.5)


def spread(points, freq):
    """Scatter that is left inside ten bins of phase: small where the period is right."""
    bins = [[] for _ in range(10)]
    for t, m in points:
        bins[int((t - T0) * freq % 1 * 10) % 10].append(m)
    return sum((m - mean(b)) ** 2 for b in bins if b for m in b)


def tcb_minus_utc(jd):
    return 69.184 + 1.550519768e-8 * (jd - 2443144.5003725) * 86400


def light_time(jd):
    """Days by which the light reaches the Sun later (+) or earlier (-) than the Earth."""
    n = jd - 2451545.0
    g = math.radians(357.528 + 0.9856003 * n)
    lam = math.radians(280.460 + 0.9856474 * n + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    r = 1.00014 - 0.01671 * math.cos(g) - 0.00014 * math.cos(2 * g)
    eps = math.radians(23.439 - 0.0000004 * n)
    sun = (r * math.cos(lam), r * math.cos(eps) * math.sin(lam), r * math.sin(eps) * math.sin(lam))
    a, d = math.radians(RA), math.radians(DEC)
    star = (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))
    return -sum(x * y for x, y in zip(sun, star)) * 499.004784 / 86400


def eclipses(day):
    start = dt.date.fromisoformat(day).toordinal() + 1721424.5
    k = math.floor((start - T0) / P) - 1
    while True:
        bjd = T0 + k * P
        utc = bjd - tcb_minus_utc(bjd) / 86400
        utc -= light_time(utc)
        if utc >= start + 1:
            return
        if utc >= start:
            yield k, utc, math.hypot(T0_ERR, k * P_ERR) * 1440
        k += 1


gaia = read("gaia_passes.csv")
a = [(float(r["bjd_tcb"]), float(r["G"])) for r in gaia if r["star"] == "A"]
b = [float(r["G"]) for r in gaia if r["star"] == "B"]
print(f"period: {P * 24:.5f} hours")
print(f"Gaia passes: {len(a)} of star A, {len(b)} of star B; scatter of B {scatter(b):.3f} mag")
best = min((spread(a, f / 20000), f / 20000) for f in range(130000, 146001))
print(f"steadiest fold of Gaia's passes between 6.5 and 7.3 rounds a day: {best[1]:.4f}, that is {24 / best[1]:.4f} hours")
low = sorted(a, key=lambda x: -x[1])[:12]
print(f"the 12 faintest passes all lie within {max(abs(phase(t)) for t, _ in low):.2f} of a round from mid-eclipse")
core = [m for t, m in a if abs(phase(t)) < 0.05]
out = [m for t, m in a if abs(phase(t)) > 0.15]
print(f"middle brightness: {median(out):.1f} outside, {median(core):.1f} within 0.05 of mid-eclipse ({len(core)} passes)")

asas = read("asas3.csv")
seen = [(float(r["hjd"]), float(r["V"])) for r in asas if r["V"]]
first = min(seen)
print(f"ASAS-3: {len(asas)} pictures, {sum(1 for r in asas if not r['V'] and float(r['hjd']) < first[0])} without the star before the first sighting, {len(seen)} with it")
print(f"first and brightest: V {first[1]:.2f} at HJD {first[0]:.2f}; last: V {max(seen)[1]:.1f}, {max(seen)[0] - first[0]:.0f} days later")
print(f"compared with G 19.0 today: {19.0 - first[1]:.1f} magnitudes")

plx, err, zero = 0.174, 0.159, -0.040
for z, name in ((1.645, "95"), (2.748, "99.7")):
    kpc = 1 / (plx - zero + z * err)
    print(f"farther than {kpc:.1f} kiloparsecs ({kpc * 3.2616:.1f} thousand light-years) at {name}%")

for day in sys.argv[1:]:
    print(f"middle of the eclipses on {day}, UTC at the Earth:")
    for k, jd, minutes in eclipses(day):
        t = dt.datetime(2000, 1, 1, 12) + dt.timedelta(days=jd - 2451545.0)
        print(f"  {t:%H:%M}  give or take {minutes:.1f} minutes (round {k})")
