"""recount.py: works out the numbers of this follow-up from cutouts.json and comparison_stars.csv.
Plain Python, no packages, no internet: python3 recount.py
The same sums as in calcium.py, which made cutouts.json from ESO's files."""
import csv, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
C = 299792.458                                                       # km/s
CUTS = json.load(open(os.path.join(HERE, "cutouts.json")))
STARS = list(csv.DictReader(open(os.path.join(HERE, "comparison_stars.csv"))))
THIS = "WDJ133914.08-331015.79"
V = 24.0                                                             # speed of calcium K, km/s
K, MG, HA, HE, CA2 = "calcium II 3934 (K)", "magnesium II 4481", "hydrogen alpha 6563", "helium I 5876", "calcium II 8542"

# window and gap in Angstrom, reach in km/s
MAIN = {K: (24, 16, 1200), MG: (12, 4, 250), "magnesium I 3838": (12, 4, 250), "calcium II 8498": (40, 14, 250),
        CA2: (40, 14, 300), "calcium II 8662": (40, 14, 300), HA: (40, 12, 300), "oxygen I 7774": (30, 10, 350), HE: (80, 35, 1785),
        "no line, 4600": (12, 4, 250), "no line, 4700": (12, 4, 250), "no line, 6440": (40, 12, 300),
        "no line, 6720": (40, 12, 300), "no line, 7745": (30, 10, 350), "no line, 7830": (30, 10, 350)}
OTHER = {K: ((26, 14, 1000), (28, 18, 1300)), HA: ((60, 20, 500), (80, 30, 1000), (100, 35, 1200)),
         HE: ((60, 25, 1275), (100, 45, 2300), (120, 60, 3060))}


def median(x):
    x = sorted(x)
    n = len(x)
    return (x[(n - 1) // 2] + x[n // 2]) / 2


def spread(x):
    return 1.4826 * median([abs(v) for v in x])


def straight(x, y):
    n, mx, my = len(x), sum(x) / len(x), sum(y) / len(y)
    b = sum((p - mx) * (q - my) for p, q in zip(x, y)) / sum((p - mx) ** 2 for p in x)
    return my - b * mx, b


def piece(star, exposure, line, v):
    """distance from the line in Angstrom, light"""
    c = next(c for c in CUTS if (c["star"], c["exposure"], c["line"]) == (star, exposure, line))
    place = c["place"] * (1 + v / C)
    return c["place"], [c["first"] + i * c["step"] - place for i in range(len(c["light"]))], c["light"]


def on_smooth_light(star, exposure, line, window, gap, v, rounds):
    """light divided by a straight line through both sides"""
    x0, d, f = piece(star, exposure, line, v)
    f = [b for a, b in zip(d, f) if abs(a) < window]
    d = [a for a in d if abs(a) < window]
    side = [abs(a) > gap for a in d]
    a, b = straight([p for p, s in zip(d, side) if s], [q for q, s in zip(f, side) if s])
    for _ in range(rounds):
        a, b = straight([p for p, s in zip(d, side) if s], [q for q, s in zip(f, side) if s])
        r = [q - a - b * p for p, q in zip(d, f)]
        limit = 3 * spread([q for q, s in zip(r, side) if s])
        side = [s and abs(q) < limit for q, s in zip(r, side)]
    return x0, d, [q / (a + b * p) for p, q in zip(d, f)], side


def missing(star, exposure, line, window, gap, reach, v=V):
    """light missing in Angstrom, and its error from the noise"""
    x0, d, y, side = on_smooth_light(star, exposure, line, window, gap, v, 5)
    z = [q - 1 for q, s in zip(y, side) if s]
    s, m = spread(z), sum(z) / len(z)
    factor = math.sqrt(max(1, 1 + 2 * sum(p * q for p, q in zip(z[1:], z)) / (len(z) - 1) / (sum((q - m) ** 2 for q in z) / len(z))))
    near = [i for i in range(len(d)) if abs(d[i]) < x0 * reach / C]
    good = [1 - y[i] for i in near if y[i] - median(y[max(0, i - 5): i + 6]) < 4 * s]      # bright spikes out
    step = (d[-1] - d[0]) / (len(d) - 1)
    return sum(good) / len(good) * len(near) * step, s * factor * math.sqrt(len(near)) * step


def solve(A, b):
    n, M = len(b), [row[:] + [q] for row, q in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                k = M[r][i] / M[i][i]
                M[r] = [x - k * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def speed(star, exposure, line, window, gap):
    """bell curve with free speed, depth, height and width; far-off points count less"""
    x0, d, y, side = on_smooth_light(star, exposure, line, window, gap, 0.0, 0)
    s = spread([q - 1 for q, k in zip(y, side) if k])
    P = [(a, b) for a, b in zip(d, y) if abs(a) < gap]

    def parts(p):
        cost, A, g = 0.0, [[0.0] * 4 for _ in range(4)], [0.0] * 4
        for a, b in P:
            t = (a - x0 * p[0] / C) / p[3]
            e = math.exp(-0.5 * t * t)
            r = (b - p[2] + p[1] * e) / s
            J = (p[1] * e * t / p[3] * x0 / C / s, e / s, -1 / s, p[1] * e * t * t / p[3] / s)
            z = 1 + r * r
            cost += math.sqrt(z) - 1
            for i in range(4):
                g[i] -= J[i] * r / math.sqrt(z)
                for j in range(4):
                    A[i][j] += J[i] * J[j] / z ** 1.5
        return cost, A, g

    p, damp = [20.0, 0.2, 1.0, 1.0], 1e-2
    cost, A, g = parts(p)
    for _ in range(300):
        B = [[A[i][j] + (damp * A[i][i] if i == j else 0) for j in range(4)] for i in range(4)]
        q = [a + b for a, b in zip(p, solve(B, g))]
        new = parts(q)
        if new[0] < cost:
            done = cost - new[0] < 1e-12
            p, (cost, A, g), damp = q, new, damp / 3
            if done:
                break
        else:
            damp *= 3
            if damp > 1e12:
                break
    return p[0], math.sqrt(solve(A, [1.0, 0, 0, 0])[0])


def pair(values, form):
    return "   ".join(form % v for v in values)


print("1. Light missing in this star, exposures 1 and 2 (Angstrom)")
for line, o in MAIN.items():
    print("   %-20s" % line, pair([missing(THIS, i, line, *o) for i in (1, 2)], "%5.2f +- %.2f"))
off = [a / b for line, o in MAIN.items() if line.startswith("no line") for a, b in (missing(THIS, i, line, *o) for i in (1, 2))]
print("   places without a line are off by at most %.1f times the error, oxygen by %s" % (
    max(map(abs, off)), pair([(a / b,) for a, b in (missing(THIS, i, "oxygen I 7774", *MAIN["oxygen I 7774"]) for i in (1, 2))], "%.1f")))

print("   magnesium 4481 by %s times" % pair([(a / b,) for a, b in (missing(THIS, i, MG, *MAIN[MG]) for i in (1, 2))], "%.1f"))

print("\n2. The same with other windows too: smallest and largest (Angstrom)")
for line in OTHER:
    all_of = [missing(THIS, i, line, *o)[0] for o in (MAIN[line],) + OTHER[line] for i in (1, 2)]
    print("   %-20s %.1f to %.1f" % (line, min(all_of), max(all_of)))

print("\n3. Light left at the bottom of calcium K (middle of 5 neighboring points)")
for i in (1, 2):
    y = on_smooth_light(THIS, i, K, 24, 16, V, 5)[2]
    h = on_smooth_light(THIS, i, HE, 80, 35, V, 5)[2]
    print("   exposure %d: %.0f%%, helium 5876 %.0f%%" % (i, *(100 * min(median(q[j - 2: j + 3]) for j in range(2, len(q) - 2)) for q in (y, h))))

print("\n4. Speed, exposures 1 and 2 (km/s)")
for line, window, gap in ((K, 24, 6), (MG, 9, 4), (CA2, 30, 9)):
    print("   %-20s" % line, pair([speed(THIS, i, line, window, gap) for i in (1, 2)], "%+5.1f +- %.1f"))

print("\n5. The same places in two featureless white dwarfs, two exposures each (Angstrom)")
for line in (K, HA, "oxygen I 7774", "calcium II 8498", CA2, "calcium II 8662"):
    print("   %-20s" % line, pair([missing(star, i, line, *MAIN[line]) for star in ("WDJ142254.17-460549.72", "WDJ170430.68-481953.11") for i in (1, 2)], "%5.2f +- %.2f"))

print("\n6. The test with known answers, and the rough amount of calcium")
known = [r for r in STARS if r["group"] == "calcium published"]
plain = [r for r in STARS if r["group"].startswith("featureless")]
seen = lambda r: float(r["K_mA"]) >= 5 * float(r["K_err_mA"]) and float(r["H_mA"]) >= 2 * float(r["H_err_mA"])
print("   calcium seen in %d of %d stars that have it, and in %d of %d featureless ones" % (sum(map(seen, known)), len(known), sum(map(seen, plain)), len(plain)))
X, Y = [math.log10(float(r["K_mA"])) for r in known], [float(r["published_log_Ca_He"]) for r in known]
a, b = straight(X, Y)
scatter = math.sqrt(sum((y - a - b * x) ** 2 for x, y in zip(X, Y)) / (len(X) - 2))
rank = lambda v: [sorted(v).index(q) for q in v]
rho = 1 - 6 * sum((p - q) ** 2 for p, q in zip(rank(X), rank(Y))) / (len(X) * (len(X) ** 2 - 1))
me = next(r for r in STARS if r["group"] == "this star")
print("   log Ca/He = %.2f x log10(K in mA) %+.2f, scatter %.2f, rank correlation %.2f" % (b, a, scatter, rho))
print("   this star, %s mA by the bell curve: log Ca/He = %.1f +- %.1f" % (me["K_mA"], a + b * math.log10(float(me["K_mA"])), scatter))
more = [(float(r["other_log_Ca_He"]) - float(r["published_log_Ca_He"]), int(r["other_Teff_K"]) - int(r["Teff_K"])) for r in known if r["other_log_Ca_He"]]
low, high = min(m for m, _ in more), max(m for m, _ in more)
print("   another paper has %d of the ten: more calcium by %.1f to %.1f (logarithm), that is %.0f to %.0f times, hotter by %d to %d K" % (
    len(more), low, high, 10 ** low, 10 ** high, min(t for _, t in more), max(t for _, t in more)))

print("\n7. Sinking time at 11,515 K, between the rows for 11,000 and 12,000 K of Koester 2009, table 6 (million years)")
for name, a, b in (("calcium", 6.18, 6.05), ("magnesium", 6.22, 6.13)):
    print("   %-10s %.1f" % (name, 10 ** (a + 0.515 * (b - a) - 6)))
