"""Recounts the numbers of the entry on the X-ray source 5XMM J174117.0-301637. Plain Python 3, no packages, a few seconds.

1. counts the particles of light around the line in spectrum.csv
2. fits the line again with a small program of its own (same model as in the study: even light behind a layer of gas, three narrow lines)
3. takes the shift of the X-ray pictures against Gaia's stars from shift-pairs.csv and works out the distance to the star
4. works out how many accidental neighbors one expects
5. turns the counts of 2008, 2009 and 2022 in brightness.csv into shares of the brightness of 18 March 2021
It doesn't cut the spectrum from the pictures of the satellites again, and it doesn't count in them again."""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))


S = [tuple(float(v) for v in r.values()) for r in read("spectrum.csv")]  # energy, counts, background counts, ratio, area


def count(lo, hi):
    return sum(r[1] for r in S if lo < r[0] < hi)


print("1. particles of light between 6.50 and 6.75 keV: %d; the same width before: %d, after: %d" % (count(6.5, 6.75), count(6.25, 6.5), count(6.75, 7.0)))
print("   all other steps of this width from 3.0 to 8.5: %d to %d" % (lambda q: (min(q), max(q)))([count(3 + i / 4, 3.25 + i / 4) for i in range(22) if not 13 <= i <= 15]))
print("   between 5 and 8.5 keV without the background: %.0f" % sum(r[1] - r[3] * r[2] for r in S if r[0] > 5))

LINES = (6.40, 6.68, 6.97)


def gas(h, e):
    "what a layer of h times 1e23 hydrogen atoms per square centimeter lets through"
    return math.exp(-h * (0.105 * (6 / e) ** 3 + (0.116 * (7.11 / e) ** 3 if e > 7.11 else 0)))


SHAPE = []
for r in S:
    row = []
    for x in LINES:
        sg = 0.155 / 2.355 * math.sqrt(x / 6.7)
        row.append(math.exp(-0.5 * ((r[0] - x) / sg) ** 2) / (sg * math.sqrt(2 * math.pi)))
    SHAPE.append(row)


def misfit(p):
    "Poisson statistics for source and background (W statistic)"
    n, slope, h, w = p[0], min(max(p[1], 0), 4), min(max(p[2], 0), 15), p[3:]
    out = 50 * (abs(slope - p[1]) + abs(h - p[2]))
    scale = math.exp(n) * 0.05
    top = [scale * (x / 6.5) ** -slope * gas(h, x) * v for x, v in zip(LINES, w)]
    for (e, s, b, r, a), shape in zip(S, SHAPE):
        m = a * (scale * (e / 6.5) ** -slope * gas(h, e) + top[0] * shape[0] + top[1] * shape[1] + top[2] * shape[2])
        if m < 1e-9:
            out += 1e4 * (1e-9 - m)
            m = 1e-9
        k = 1 + r
        c = k * m - r * (s + b)
        g = max((math.sqrt(max(c * c + 4 * k * r * b * m, 0)) - c) / (2 * k * r), 0)
        u = m + r * g
        out += 2 * (u - s + g - b)
        if s > 0:
            out += 2 * s * math.log(s / u)
        if b > 0:
            out += 2 * b * math.log(b / max(g, 1e-12))
    return out


def smallest(f, x, step):
    "simplex search (Nelder and Mead)"
    P = [list(x)] + [[v + (step[i] if i == j else 0) for i, v in enumerate(x)] for j in range(len(x))]
    F = [f(p) for p in P]
    for _ in range(1500):
        o = sorted(range(len(P)), key=F.__getitem__)
        P, F = [P[i] for i in o], [F[i] for i in o]
        if F[-1] - F[0] < 1e-4:
            break
        mid = [sum(p[i] for p in P[:-1]) / (len(P) - 1) for i in range(len(x))]
        move = lambda t: [m + t * (q - m) for m, q in zip(mid, P[-1])]
        a = move(-1)
        fa = f(a)
        if fa < F[0]:
            b = move(-2)
            fb = f(b)
            P[-1], F[-1] = (b, fb) if fb < fa else (a, fa)
        elif fa < F[-2]:
            P[-1], F[-1] = a, fa
        else:
            b = move(-0.5 if fa < F[-1] else 0.5)
            fb = f(b)
            if fb < min(fa, F[-1]):
                P[-1], F[-1] = b, fb
            else:
                P = [P[0]] + [[(u + v) / 2 for u, v in zip(P[0], p)] for p in P[1:]]
                F = [F[0]] + [f(p) for p in P[1:]]
    return P[0], F[0]


def fit(line=None):
    "line: strength of the 6.7 line in keV, held fixed; None: free"
    full = (lambda x: x) if line is None else (lambda x: x[:4] + [line] + x[4:])
    best = None
    for slope, h in ((0.3, 3.0), (1.5, 5.0)):
        x = [math.log(100) + 0.09 * h, slope, h, 0.1] + ([1.0] if line is None else []) + [0.1]
        step = [0.3, 0.5, 1.5, 0.15] + ([0.2] if line is None else []) + [0.15]
        for _ in range(2):
            x, v = smallest(lambda q: misfit(full(q)), x, step)
        if best is None or v < best[1]:
            best = (full(x), v)
    return best


p, w = fit()
print("2. line of very hot iron: %.0f eV (6.4 keV: %.0f, 6.97 keV: %.0f), gas %.1f, slope %.1f; without it the fit is worse by %.0f" % (1000 * p[4], 1000 * p[3], 1000 * p[5], p[2], p[1], fit(0.0)[1] - w))
print("   worse at the printed ends: " + ", ".join("%d eV by %.1f" % (x, fit(x / 1000)[1] - w) for x in (650, 840, 1344, 1679)) + " (1 is one error, 4 are two)")

PLACES = {r["what"]: (float(r["ra_2000"]), float(r["dec_2000"])) for r in read("places.csv")}


def offset(a, b):
    return (a[0] - b[0]) * math.cos(math.radians(30.2767)) * 3600, (a[1] - b[1]) * 3600


print("3. distance of the X-ray place in arcseconds")
pairs = [r for r in read("shift-pairs.csv") if r["picture"].startswith("5XMM")]
used = [(float(r["offset_east_arcsec"]), float(r["offset_north_arcsec"])) for r in pairs if r["used"] == "yes"]
shift = [sum(q[i] for q in used) / len(used) for i in (0, 1)]
print("   5XMM is shifted by %.2f east, %.2f north = %.1f (%d of %d pairs with Gaia's stars)" % (shift[0], shift[1], math.hypot(*shift), len(used), len(pairs)))
for star in ("star G358.3644+00.0980", "star to the north-east", "star to the south-west"):
    d = offset(PLACES["5XMM, all days together"], PLACES[star])
    print("   to the %-24s as listed %.2f, without the shift %.2f" % (star, math.hypot(*d), math.hypot(d[0] - shift[0], d[1] - shift[1])))

d = offset(PLACES["4XMM, all days together"], PLACES["star G358.3644+00.0980"])
print("   4XMM, the older catalog, to the star G358.3644+00.0980   as listed %.2f" % math.hypot(*d))
for day, number in (("29 September 2018", "0823030101"), ("18 March 2021", "0886010601"), ("24 March 2021", "0886010701")):
    q = [(float(r["offset_east_arcsec"]), float(r["offset_north_arcsec"])) for r in read("shift-pairs.csv") if r["picture"] == number and r["used"] == "yes"]
    d = offset(PLACES["XMM, " + day], PLACES["star G358.3644+00.0980"])
    print("   XMM, %s: as listed %.2f, without that day's shift %.2f (%d pairs)" % (day, math.hypot(*d), math.hypot(d[0] - sum(x[0] for x in q) / len(q), d[1] - sum(x[1] for x in q) / len(q)), len(q)))

print("4. accidental neighbors within 1.5 arcseconds of 127 stars, with 1,826 X-ray sources in one degree: %.2f" % (127 * 1826 * 1.5 ** 2 / 3600 ** 2))
known = [r for r in read("sources.csv") if r["kind"].startswith("Wolf-Rayet")]
print("   known pairs: %s to %s eV, %d spectra of %d stars" % (min((r["eV_6.68"] for r in known), key=float), max((r["eV_6.68"] for r in known), key=float), len(known), len({r["source"].split(",")[0] for r in known})))

print("5. brightness as a share of that of 18 March 2021, with the range of 95 percent")
X = [i * 0.005 for i in range(1200)]
SCALE = [(1.25 ** (-2.5 + i / 8), math.exp(-0.5 * (-2.5 + i / 8) ** 2)) for i in range(41)]  # the scale between the telescopes may be off by 25 percent


def share(chance):
    "middle and 95 percent range; chance(x): how well x times the expected number fits what was counted"
    v = [sum(w * math.exp(chance(x * s)) for s, w in SCALE) for x in X]
    out, run = [], 0
    for x, y in zip(X, v):
        run += y / sum(v)
        while len(out) < 3 and run >= (0.025, 0.5, 0.975)[len(out)]:
            out.append(x - 0.005 * (run - (0.025, 0.5, 0.975)[len(out)]) * sum(v) / y)
    return out


ranges = []
for r in read("brightness.csv"):
    lo, hi = float(r["low_95"]), float(r["high_95"])
    if r["expected_at_the_brightness_of_18_March_2021"]:
        n, b, net, full = (float(r[k]) for k in ("counted", "background", "net", "expected_at_the_brightness_of_18_March_2021"))
        if r["telescope"] == "Chandra":
            lo, mid, hi = share(lambda q: n * math.log(q * full + b) - q * full - b - n * math.log(n) + n)
        else:
            err = float(r["net_error"])
            lo, mid, hi = share(lambda q: -0.5 * ((net - q * full) / err) ** 2)
        print("   %s, %s: %.2f (%.2f to %.2f)" % (r["date"], r["telescope"], mid, lo, hi))
    if not r["date"].startswith("2021"):
        ranges.append((lo, hi))
print("   one steady level that lies in all four ranges: %.2f to %.2f" % (max(a for a, _ in ranges), min(b for _, b in ranges)))
rim = [2, 6, 7, 5, 5, 4, 1, 2, 3, 2, 4, 4, 3, 2, 6]
m = sum(rim) / len(rim)
p = 1 - sum(math.exp(-m) * m ** k / math.factorial(k) for k in range(12))
print("   5 August 2009: %.1f particles on average at %d other places along the rim of the chip; 12 or more by chance: once in %.0f" % (m, len(rim), 1 / p))
