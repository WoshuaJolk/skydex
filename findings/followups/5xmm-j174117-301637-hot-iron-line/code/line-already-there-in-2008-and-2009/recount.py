"""Fits the line of very hot iron again in the light of 4 October 2008 and 26 February 2009 (satellite Suzaku). Plain Python 3, no packages, under a minute.

spectrum.csv: particles of light by energy, in steps of 50 eV, both days added together. "circle": around the source, "ring": around that,
background only; times "ring_scale" it gives what belongs into the circle.
strengths.csv: all measured strengths of the line at 6.7 keV, in electronvolts.
This doesn't count in the satellite's pictures again."""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
S = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(HERE, "spectrum.csv")))]
T = list(csv.DictReader(open(os.path.join(HERE, "strengths.csv"))))
LINES = (6400.0, 6680.0, 6966.0)
SHIFT = -13.0  # the calibration lamps in the same pictures come out 13 eV too low
BLUR = ((0.62, 73.0), (0.38, 90.0))  # share and width of the two kinds of detectors, from the same lamps
STEP = 50.0


def bell(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def shape(e, own=0.0):
    "share of a line's light that falls into each step"
    out = []
    for r in S:
        out.append(sum(w * (bell((r["to_ev"] - e - SHIFT) / math.hypot(s, own)) - bell((r["from_ev"] - e - SHIFT) / math.hypot(s, own))) for w, s in BLUR))
    return out


NARROW = [shape(e) for e in LINES]


def misfit(p, lines, shapes):
    "p: logarithm of the smooth light at 6.5 keV, its slope, then the strengths in keV. Source and ring are both treated as counts"
    level = lambda e: math.exp(max(min(p[0] + p[1] * (e - 6500) / 1000, 20), -20))
    top = [level(e) * w * 1000 / STEP for e, w in zip(lines, p[2:])]
    out = 1000 * sum(min(w + 0.3, 0) ** 2 for w in p[2:])
    for i, r in enumerate(S):
        n, b, t = r["circle"], r["ring"], r["ring_scale"]
        m = max(level((r["from_ev"] + r["to_ev"]) / 2) + sum(a * q[i] for a, q in zip(top, shapes)), 1e-6)
        c = (n + b) * t - (1 + t) * m
        f = max((c + math.sqrt(c * c + 4 * (1 + t) * b * t * m)) / (2 * (1 + t)), 1e-9)
        out += 2 * (m + f - n + f / t - b)
        if n:
            out += 2 * n * math.log(n / (m + f))
        if b:
            out += 2 * b * math.log(b * t / f)
    return out


def smallest(f, x, step):
    "simplex search (Nelder and Mead)"
    P = [list(x)] + [[v + (step[i] if i == j else 0) for i, v in enumerate(x)] for j in range(len(x))]
    F = [f(p) for p in P]
    for _ in range(1500):
        o = sorted(range(len(P)), key=F.__getitem__)
        P, F = [P[i] for i in o], [F[i] for i in o]
        if F[-1] - F[0] < 1e-5:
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


def fit(held=None, lines=LINES, shapes=NARROW, which=1):
    "held: strength of line number `which` in keV, held fixed. None: all strengths free"
    full = (lambda x: x) if held is None else (lambda x: x[:2 + which] + [held] + x[2 + which:])
    k = len(lines) - (held is not None)
    best = None
    for slope in (-0.3, 0.3):
        x = [math.log(5.0), slope] + [0.4] * k
        for _ in range(2):
            x, v = smallest(lambda q: misfit(full(q), lines, shapes), x, [0.3, 0.3] + [0.3] * k)
        if best is None or v < best[1]:
            best = (full(x), v)
    return best


p, least = fit()
strength = p[3]


def end(way, worse):
    "where the fit has become worse by `worse`"
    a, b = 0.0, 0.1
    while fit(strength + way * b)[1] - least < worse:
        a, b = b, b * 1.6
    for _ in range(12):
        m = (a + b) / 2
        a, b = (m, b) if fit(strength + way * m)[1] - least < worse else (a, m)
    return 1000 * (strength + way * (a + b) / 2)


circle, back = sum(r["circle"] for r in S), sum(r["ring"] * r["ring_scale"] for r in S)
near = [r for r in S if 6550 <= r["from_ev"] < 6850]
print("1. particles of light from 4.5 to 7.3 keV: %d, of them %d background; from 6.55 to 6.85 keV without the background: %d" % (circle, round(back), round(sum(r["circle"] - r["ring"] * r["ring_scale"] for r in near))))
lo1, hi1, lo2, hi2 = end(-1, 1), end(1, 1), end(-1, 4), end(1, 4)
print("2. line of very hot iron at 6.7 keV: %.0f eV, one error %.0f to %.0f, two errors %.0f to %.0f" % (1000 * strength, lo1, hi1, lo2, hi2))
print("   without it the fit is worse by %.0f (%.1f errors)" % (fit(0.0)[1] - least, math.sqrt(fit(0.0)[1] - least)))
print("   at 6.4 keV: %.0f eV, without it worse by %.0f; at 6.97 keV: %.0f eV" % (1000 * p[2], fit(0.0, which=0)[1] - least, 1000 * p[4]))
now = [r for r in T if "2021" in r["light"]][0]
x, a, b = float(now["strength_ev"]), float(now["two_errors_low"]), float(now["two_errors_high"])
print("3. against 2021 (%.0f eV): %.2f times as strong, two errors %.2f to %.2f times" % (x, 1000 * strength / x, lo2 / x, hi2 / x))
gap = (x - 1000 * strength) / math.hypot((hi2 - 1000 * strength) / 2, (x - a) / 2)
print("   difference %.1f errors; by the rule fixed before (line there, less than 2 errors apart, 2021 inside our two errors): %s" % (gap, "fits 2021" if abs(gap) < 2 and lo2 < x < hi2 else "doesn't fit"))
wide = min(((e, own) + fit(None, (e,), (shape(e, own),)) for e in range(6560, 6641, 20) for own in range(100, 181, 20)), key=lambda q: q[3])
print("4. one single wide line instead of three narrow ones: near %.2f keV, %d eV wide, %.0f eV strong; it fits as well (%.1f against %.1f)" % (wide[0] / 1000, wide[1], 1000 * wide[2][2], wide[3], least))
