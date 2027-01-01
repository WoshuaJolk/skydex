"""Recounts this entry in plain Python (no packages, no network, about a second):  python3 check.py
1. orbits.csv holds one orbit for each pair of names: a place and a speed on one day. The program carries it through all the years, with the Sun and eight planets pulling, and compares it with every night of both names (nights.csv). If one body made both arcs, the misses stay as small as the errors of the measurements.
2. "joining costs": the sum of squared misses of the common orbit, less the two sums when each name gets an orbit of its own. For one body about 6 (4 if a name has only two nights).
3. Two forecasts from places that neither name knows (third-places.csv): an orbit of the second name and these places, made without the first name, against the nights of the first name.
4. The exam, the brightness and the count of chance pairs, from their tables. "Room" says how far a pair of orbits can be bent to fit. A pair counts only with room below a limit: -5 as fixed before the look, -6 by the same rule after chance was counted again.
To find the orbits from nothing instead of checking them: join.py (needs numpy)."""
import csv, os
from math import sqrt, radians, degrees, sin, cos, acos, exp, pi
HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
C = 173.1446327; GM = 0.01720209895**2; ARC = radians(1 / 3600)   # light in au a day; the Sun's pull; one arcsecond
MASS = [1., 1/6023600., 1/408523.72, 1/328900.56, 1/3098703.6, 1/1047.3486, 1/3497.898, 1/22902.98, 1/19412.24]   # Sun, Mercury ... Neptune
PL = [[float(v) for v in r] for r in list(csv.reader(open(os.path.join(HERE, "planets.csv"))))[1:]]; T0 = PL[0][0]; H = 20.
PL = [[(GM * MASS[k], *r[1 + 3 * k:4 + 3 * k]) for k in range(9)] for r in PL]

def pull(x, y, z, i):
    a = b = c = 0.
    for m, X, Y, Z in PL[i]: p, q, r = X - x, Y - y, Z - z; d = p * p + q * q + r * r; f = m / (d * sqrt(d)); a += f * p; b += f * q; c += f * r
    return a, b, c

def step(s, i, h):
    """Runge-Kutta, one step of 20 days forward or back; planets every 10 days"""
    k = 1 if h > 0 else -1; x, v = s[:3], s[3:]; a = pull(*x, i); b = pull(*[p + h / 2 * q for p, q in zip(x, v)], i + k); c = pull(*[p + h / 2 * q + h * h / 4 * r for p, q, r in zip(x, v, a)], i + k); d = pull(*[p + h * q + h * h / 2 * r for p, q, r in zip(x, v, b)], i + 2 * k)
    return [p + h * q + h * h / 6 * (e + f + g) for p, q, e, f, g in zip(x, v, a, b, c)] + [q + h / 6 * (e + 2 * f + 2 * g + w) for q, e, f, g, w in zip(v, a, b, c, d)]

def misses(orbit, nights):
    """how far each night lies from the orbit, in errors"""
    day = float(orbit["day"]); s = [float(orbit[k]) for k in ("x", "y", "z", "vx", "vy", "vz")]; W = {0: s}; i0 = int((day - T0) / 10)
    for sign, away in ((1, max(float(r["day"]) for r in nights) - day), (-1, day - min(float(r["day"]) for r in nights))):
        s = W[0]
        for n in range(max(0, int(away / H)) + 2): s = step(s, i0 + sign * 2 * n, sign * H); W[sign * (n + 1)] = s
    out = []
    for r in nights:
        t, o = float(r["day"]), [float(r[k]) for k in "xyz"]; far = 40.
        for _ in range(4):                                   # light left the body earlier than it arrived
            q = (t - far / C - day) / H; j = int(q // 1); u = q - j; A, B = W[j], W[j + 1]; e, f, g, h = (1 + 2 * u) * (1 - u)**2, u * (1 - u)**2 * H, u * u * (3 - 2 * u), u * u * (u - 1) * H
            p = [e * A[k] + f * A[k + 3] + g * B[k] + h * B[k + 3] - o[k] for k in range(3)]; far = sqrt(sum(v * v for v in p))
        a, d = radians(float(r["ra"])), radians(float(r["dec"])); dot = lambda w: sum(m * n for m, n in zip(p, w)); front = dot((cos(d) * cos(a), cos(d) * sin(a), sin(d))) * ARC * float(r["error"])
        out.append(sqrt((dot((-sin(a), cos(a), 0)) / front)**2 + (dot((-sin(d) * cos(a), -sin(d) * sin(a), cos(d))) / front)**2))
    return out

def shape(o):
    """half axis (au), eccentricity, tilt against the Earth's path"""
    x, v = [float(o[k]) for k in "xyz"], [float(o["v" + k]) for k in "xyz"]; g = GM * sum(MASS); r = sqrt(sum(p * p for p in x)); a = 1 / (2 / r - sum(p * p for p in v) / g); h = (x[1] * v[2] - x[2] * v[1], x[2] * v[0] - x[0] * v[2], x[0] * v[1] - x[1] * v[0]); hh = sum(p * p for p in h); k = radians(23.4392911)
    return a, sqrt(max(0, 1 - hh / g / a)), degrees(acos((cos(k) * h[2] - sin(k) * h[1]) / sqrt(hh)))

def poisson(n, up):
    """the mean at which n or fewer (up) or n or more (not up) events come in 2.5 of 100 cases"""
    lo, hi = 0., 60.
    if n == 0 and not up: return 0.
    for _ in range(60):
        m = (lo + hi) / 2; t = c = exp(-m)
        for i in range(1, (n if up else n - 1) + 1): t *= m / i; c += t
        lo, hi = (m, hi) if c > (.025 if up else .975) else (lo, m)
    return m

def odds(c, k):
    """how often true pairs cost at least c for k numbers (k even)"""
    s = t = 1.
    for i in range(1, k // 2): t *= c / 2 / i; s += t
    return s * exp(-c / 2)

LIMIT = -6
if __name__ == "__main__":
    P, O = read("pairs.csv"), {(r["first"], r["second"], r["orbit"]): r for r in read("orbits.csv")}; N = {}
    for r in read("nights.csv"): N.setdefault(r["name"], []).append(r)
    total = [0, 0]; print("%-23s %9s %8s %6s %6s %14s   %s" % ("pair", "half axis", "misses", "free", "worst", "joining costs", "true pairs cost as much in"))
    for r in P:
        a, b = r["first"], r["second"]; A, B = [[q for q in N[n] if not q["left_out"]] for n in (a, b)]; both, one, two = [misses(O[a, b, k], n) for k, n in (("both", A + B), ("first", A), ("second", B))]; S, S1, S2 = [sum(m * m for m in q) for q in (both, one, two)]
        free = 2 * len(both) - 6; k = free - sum(max(0, 2 * len(q) - 6) for q in (A, B)); cost = S - S1 - S2; axis, e, tilt = shape(O[a, b, "both"]); print("%-11s %-11s %9.3f %8.1f %6d %6.1f %9.1f for %d %9.3f%s" % (a, b, axis, S, free, max(both), cost, k, odds(cost, k), "   (without the night of %s)" % r["left_out"] if r["left_out"] else ""))
        assert free == int(r["free"]) and abs(S - float(r["sum"])) < .3 and abs(axis - float(r["half_axis_au"])) < .02 and abs(e - float(r["eccentricity"])) < .001 and abs(tilt - float(r["tilt"])) < .01 and abs(cost - float(r["joining_costs"])) < .3 and k == int(r["joining_free"]), r
        if not r["left_out"] and float(r["room"]) < LIMIT: total[0] += cost; total[1] += k
    whole = [r for r in P if not r["left_out"]]; strict = [r for r in whole if float(r["room"]) < LIMIT]; known = lambda q: sum(bool(r["found_before_by"]) for r in q); off = [r for r in strict if r["group"].startswith("off the list")]; left = [r for r in strict if r not in off]; assert [len(whole), known(whole), len(strict), known(strict), len(off), len(left), known(left)] == [14, 6, 12, 6, 1, 11, 6] and all(r["group"] in ("candidate", "known before") for r in left)
    print("pairs with every night: %d with room below -5, %d of them known before; %d with room below -6, %d of them known before. Joining these %d costs %.1f for %d, true pairs that much in %.2f of all cases" % (len(whole), known(whole), len(strict), known(strict), len(strict), *total, odds(*total)))
    print("off the list since, by our rule for old pictures (see the follow-up): %s with %s. That leaves %d pairs, %d of them known before" % (off[0]["first"], off[0]["second"], len(left), known(left)))
    T = {}
    for r in read("third-places.csv"): T.setdefault((r["first"], r["second"]), []).append(r)
    for (a, b), q in T.items():
        arcsec = lambda n: [dict(r, error=1) for r in n]; far = misses(O[a, b, "without first"], arcsec(N[a])); near = misses(O[a, b, "both"], arcsec(q)); o = dict(O[a, b, "without first"]); fit = sum(m * m for m in misses(o, N[b] + q)); free = 2 * len(N[b] + q) - 6
        print("%s with %s, third places from %s: the common orbit, which doesn't know them, passes them at %.1f to %.1f arcseconds.\n   An orbit made of them and %s (misses %.1f for %d) passes the %d nights of %s at %s arcseconds" % (a, b, q[0]["source"], min(near), max(near), b, fit, free, len(far), a, ", ".join("%.2f" % m for m in far))); assert max(far) < .5 and fit < free + 3 * sqrt(2 * free)
    print("brightness of the two names, 14 pairs: apart by %.2f magnitudes at most" % max(float(r["apart"]) for r in read("brightness.csv") if r["one_night_left_out"] == "no"))
    E = [r for r in read("exam.csv") if r["end"] != "one-night arc"]; ok = lambda r, limit: r["end"] in ("found", "all but one") and float(r["room"]) < limit; short = lambda r: min(float(r["days_1"]), float(r["days_2"])) < 1.5
    for t, q in (("both names 1.5 days or longer (asked: 60 of 100)", [r for r in E if not short(r)]), ("8 or more years apart (asked: 50 of 100)", [r for r in E if float(r["years_apart"]) >= 8]), ("one of them shorter", [r for r in E if short(r)])): print("exam, %s: %d of %d with room below -6 (%d with -5)" % (t, sum(ok(r, -6) for r in q), len(q), sum(ok(r, -5) for r in q)))
    L = read("chance.csv"); print("Chance pairs expected in one search (behind it the range that holds 95 of 100 cases). The rule asks for fewer than 0.1 in every column:")
    def count(sets, limit, kept, half=False):
        n = sum(int(next(r["copies"] for r in L if r["moved"] == m)) for m in sets); q = [float(r["weight"]) * (.5 if half and r["names"] == "two old" else 1) for r in L if r["moved"] in sets and float(r["room"]) < limit and r["nights"] in kept]; w = sum(q) / len(q) if q else 1.25
        return sum(q) / n, poisson(len(q), False) * w / n, poisson(len(q), True) * w / n
    near = ("near, first set", "near, second set")
    for name, sets in (("far, in time", ("far, in time",)), ("far, in place", ("far, in place",)), ("near, both sets", near), ("near, first set", near[:1]), ("near, second set", near[1:]), ("near, any direction", ("near, any direction",))):
        for limit in (-5, -5.5, -6): print("  moved %-20s room below %4.1f: every night %.3f (%.3f to %.3f), one left out %.3f (%.3f to %.3f), together %.3f (%.3f to %.3f)" % (name + ",", limit, *count(sets, limit, ("all",)), *count(sets, limit, ("one left out",)), *count(sets, limit, ("all", "one left out"))))
    c = [count(near, x, ("all", "one left out"))[0] for x in (-5, -5.5, -6)]; assert c[0] > .1 and c[1] > .1 and c[2] < .1
    print("A copy tries two old names twice, the real list only once. Counted once, with every night and room below -6, both near sets: %.3f (%.3f to %.3f)" % count(near, -6, ("all",), True))
