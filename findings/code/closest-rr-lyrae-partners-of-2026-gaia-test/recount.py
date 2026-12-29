#!/usr/bin/env python3
"""Measures the slide of ten stars again from Gaia's positions and counts the numbers of the entry again.

Plain Python 3, no packages, no network. Takes a few seconds.

    python3 recount.py

The ten: the eight closest reported partners, and the two stars that do slide (BB Virginis, AL Canis Minoris).
The other 70 stars with data aren't fitted again here, their positions would be too large for this folder.
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
problems = []


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(what, ours, table, slack=0.0):
    good = ours == table if isinstance(ours, str) else abs(ours - float(table)) <= slack
    if not good:
        problems.append("%s: worked out %s, table says %s" % (what, ours, table))


def middle(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def percentile(v, p):
    v = sorted(v)
    x = (len(v) - 1) * p / 100
    i = min(int(x), len(v) - 2)
    return v[i] + (x - i) * (v[i + 1] - v[i])


def cholesky(M):
    n = len(M)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = M[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            L[i][j] = math.sqrt(s) if i == j else s / L[j][j]
    return L


def solve(L, b):
    n = len(b)
    y = [0.0] * n
    for i in range(n):
        y[i] = (b[i] - sum(L[i][k] * y[k] for k in range(i))) / L[i][i]
    for i in reversed(range(n)):
        y[i] = (y[i] - sum(L[k][i] * y[k] for k in range(i + 1, n))) / L[i][i]
    return y


def terms(P):
    """place = where the star stands + motion + parallax + three color terms + a slow bend + the slide"""
    g0 = middle([p["g"] for p in P])
    A = []
    for p in P:
        s, k, t, m = math.sin(p["a"]), math.cos(p["a"]), p["t"], p["g"] - g0
        q = 10 ** (0.4 * m) - 1          # light at the star's middle / light now - 1
        A.append([s, k, t * s, t * k, p["plx"], p["c"], m, m * p["c"], t * t * s / 2, t * t * k / 2, q * s, q * k])
    return A


GRID = [0.0] + [0.01 * (20 / 0.01) ** (i / 69) for i in range(70)]


def slide(P):
    """size, error, direction, own scatter, used"""
    A = terms(P)
    n, m = len(P), 12
    scale = [math.sqrt(sum(row[j] ** 2 for row in A) / n) or 1 for j in range(m)]
    A = [[row[j] / scale[j] for j in range(m)] for row in A]
    ok = [True] * n
    for _ in range(4):
        best = None
        for X in GRID:                   # one more error, common to all passages: the most likely one
            w = [1 / (p["e"] ** 2 + X * X) if o else 0.0 for p, o in zip(P, ok)]
            N = [[0.0] * m for _ in range(m)]
            b = [0.0] * m
            for row, p, q in zip(A, P, w):
                if q:
                    for i in range(m):
                        z = q * row[i]
                        b[i] += z * p["w"]
                        Ni = N[i]
                        for j in range(i + 1):
                            Ni[j] += z * row[j]
            for i in range(m):
                for j in range(i):
                    N[j][i] = N[i][j]
            L = cholesky(N)
            x = solve(L, b)
            r = [p["w"] - sum(u * v for u, v in zip(row, x)) for row, p in zip(A, P)]
            like = sum(q * z * z - math.log(q) for q, z in zip(w, r) if q) + 2 * sum(math.log(L[i][i]) for i in range(m))
            if best is None or like < best[0]:
                best = (like, X, x, L, r)
        _, X, x, L, r = best
        new = [abs(z) / math.hypot(p["e"], X) < 5 for z, p in zip(r, P)]
        if new == ok:
            break
        ok = new
    columns = [solve(L, [1.0 if i == j else 0.0 for i in range(m)]) for j in (10, 11)]
    v = [[columns[0][10] / scale[10] ** 2, columns[0][11] / scale[10] / scale[11]],
         [columns[1][10] / scale[10] / scale[11], columns[1][11] / scale[11] ** 2]]
    half, diff = (v[0][0] + v[1][1]) / 2, (v[0][0] - v[1][1]) / 2
    x1, x2 = x[10] / scale[10], x[11] / scale[11]
    return dict(size=math.hypot(x1, x2), err=math.sqrt(half + math.hypot(diff, v[0][1])),
                toward=math.degrees(math.atan2(x1, x2)) % 360, scatter=X, used=sum(ok))


def light(dm, g):
    """steady light of a partner dm magnitudes fainter than the star alone, when both together stood g magnitudes
    below the star's middle; in units of all light at the middle"""
    r = 10 ** (-0.4 * dm)
    return 10 ** (-0.4 * g) * r / (1 + r)


def turn(a, b):
    return abs((a - b + 180) % 360 - 180)


stars = {r["star"]: r for r in read("stars-81.csv")}
reports = {}
for r in read("reported-ten.csv"):
    reports.setdefault(r["star"], []).append(r)
places = {}
for r in read("positions-ten.csv"):
    places.setdefault((r["star"], r["gaias_own_choice"]), []).append(
        dict(t=float(r["years_from_2017_5"]), a=float(r["scan_angle_rad"]), w=float(r["place_mas"]),
             e=float(r["error_mas"]), plx=float(r["parallax_factor"]), c=float(r["color_factor"]), g=float(r["g_mag"])))

print("The eight closest partners. Slides in thousandths of an arcsecond (mas)")
found = {}
for name in sorted({n for n, _ in places}):
    P = places[name, "yes"]
    m = slide(P)
    t = stars[name]
    check(name + " slide", m["size"], t["slide_mas"], 0.0016)
    check(name + " error", m["err"], t["slide_error_mas"], 0.0011)
    check(name + " direction", turn(m["toward"], float(t["slide_toward_deg"])), 0, 1.5)
    check(name + " passages used", m["used"], t["passages"])
    g0 = middle([p["g"] for p in P])
    faint = percentile([p["g"] - g0 for p in P], 95)
    if name not in reports:
        half = sorted(P, key=lambda p: p["t"])
        h = [slide(half[:len(P) // 2]), slide(half[len(P) // 2:])]
        apart = turn(h[0]["toward"], h[1]["toward"])
        counts = m["size"] > 7 * m["err"] and all(x["size"] > 3 * x["err"] for x in h) and apart <= 40
        found[name] = "slides" if counts else "quiet"
        s = m["size"]
        print("  %-9s %.3f +- %.3f toward %3.0f, halves %.1f and %.1f errors, %.0f degrees apart: %s. A partner as bright"
              " as the star: %.1f mas away; 2 magnitudes fainter: %.0f; 3 fainter: %.0f"
              % (name, s, m["err"], m["toward"], h[0]["size"] / h[0]["err"], h[1]["size"] / h[1]["err"], apart,
                 found[name], s / light(0, 0), s / light(2, 0), s / light(3, 0)))
        continue
    R = reports[name]
    g = float(R[0]["g_at_picture_minus_middle"])
    for r in R:
        check(name + " would slide", float(r["distance_mas"]) * light(float(r["fainter_by_mag"]), g), r["would_slide_mas"], 0.011)
    near = 0.85 * float(R[0]["orbit_closest"]) * min(float(r["distance_mas"]) for r in R)
    dm = max(float(r["fainter_by_mag"]) for r in R)
    weakest = near * light(dm + 1.3, max(g, faint))
    check(name + " weakest", weakest, R[0]["weakest_mas"], 0.0051)
    a = slide(places[name, "no"])
    words = ["not there as reported" if x["size"] + 3.5 * x["err"] < weakest else "can't tell" for x in (m, a)]
    found[name] = words[0] if words[0] == words[1] else "can't tell"
    check(name + " result", found[name], R[0]["result"])
    q = (m["size"] + 3.5 * m["err"]) / near / 10 ** (-0.4 * max(g, faint))
    more = -2.5 * math.log10(q / (1 - q)) - dm    # so much fainter than reported it could be and still be noticed
    print("  %-9s would slide %-14s weakest %.2f | measured %.3f +- %.3f, all strips %.3f +- %.3f | %s%s"
          % (name, " and ".join(r["would_slide_mas"] for r in R) + ",", weakest, m["size"], m["err"], a["size"], a["err"],
             found[name], " (noticed even if %.1f magnitudes fainter than reported)" % more
             if found[name] == "not there as reported" else ""))


def share(k, n):
    """k of n in percent, with the range that holds 95 in 100 (Clopper and Pearson)"""
    def tail(p, lo, hi):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(lo, hi + 1))

    def find(f):
        a, b = 0.0, 1.0
        for _ in range(60):
            c = (a + b) / 2
            a, b = (c, b) if f(c) else (a, c)
        return 100 * a
    low = 0.0 if k == 0 else find(lambda p: tail(p, k, n) < 0.025)
    high = find(lambda p: tail(p, 0, k) > 0.025)
    return "%d of %d = %.1f in 100 (%.1f to %.1f)" % (k, n, 100 * k / n, low, high)


gone = sum(v == "not there as reported" for v in found.values())
data = [r for r in stars.values() if r["slide_mas"]]
sliding = [r["star"] for r in data if r["slide_counts"] == "yes"]
open_ = [n for n in reports if reports[n][0]["result"] == "can't tell"]
limits = sorted(float(r["faintest_partner_at_30_mas_mag"]) for r in data)
print("\nNot there as reported: %d of 8. Undecided of the ten: %s" % (gone, ", ".join(open_)))
print("Reported partners shown to stand: %s. If all undecided ones stood: %s" % (share(0, 81), share(len(open_), 81)))
print("With the two stars that slide, too: %s" % share(len(open_) + len(sliding), 81))
print("The report's own share: %s" % share(10, 81))
print("Stars that slide: %s: %s" % (", ".join(sliding), share(len(sliding), len(data))))
print("Next: " + ", ".join("%s %.1f errors" % (r["star"], float(r["slide_mas"]) / float(r["slide_error_mas"]))
                           for r in sorted(data, key=lambda r: -float(r["slide_mas"]) / float(r["slide_error_mas"]))[2:4]))
print("Faintest partner noticed 30 mas away: middle star %.1f magnitudes (1 in %.0f), worst %.2f (1 in %.0f)"
      % (middle(limits), 10 ** (0.4 * middle(limits)), limits[0], 10 ** (0.4 * limits[0])))
if (gone, len(open_), sorted(sliding), len(data)) != (7, 3, ["AL CMi", "BB Vir"], 80):
    problems.append("counts")

p = read("planted.csv")
add = lambda k: sum(int(r[k]) for r in p)
print("\nPlanted into %d other stars: as reported %d of %d recognized; weakest %d recognized, %d can't tell, %d \"not there\""
      % (len(p), add("as_reported_recognized"), add("as_reported_planted"), add("weakest_recognized"),
         add("weakest_cant_tell"), add("weakest_not_there")))
print("Nothing planted: \"not there\" %d of %d, all eight reports" % (add("nothing_planted_not_there"),
      add("nothing_planted_not_there") + add("nothing_planted_cant_tell")))
k = read("known-slides.csv")
print("Known slides: %d of %d agree" % (sum(r["agrees"] == "yes" for r in k), len(k)))
n = read("nameless-20.csv")
print("Second measurement without names: same word %d of %d, for the stars' own data %d of %d"
      % (sum(r["first_word"] == r["second_word"] for r in n), len(n),
         sum(r["first_word"] == r["second_word"] for r in n if r["what_it_was"] == "the star's own"),
         sum(r["what_it_was"] == "the star's own" for r in n)))
line = {}
for r in read("line-overhead.csv"):
    line.setdefault(r["star"], []).append(all(float(x) <= 20 for x in r["partner_off_the_line_deg"].split(" and ")))
near = sum(any(v) for v in line.values())
q = 20 / 90
print("Within 20 degrees of the line to the point overhead: %d of %d stars, by accident in %.0f of 100 cases"
      % (near, len(line), 100 * sum(math.comb(len(line), i) * q ** i * (1 - q) ** (len(line) - i)
                                    for i in range(near, len(line) + 1))))

print("\n" + ("Everything fits the tables." if not problems else "DOESN'T FIT:\n" + "\n".join(problems)))
sys.exit(bool(problems))
