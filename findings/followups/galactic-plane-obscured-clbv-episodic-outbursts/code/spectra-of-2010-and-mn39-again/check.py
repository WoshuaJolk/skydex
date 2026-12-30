"""Counts the numbers of this follow-up again from the tables beside it. Plain Python, no packages, a few seconds.

    python3 check.py          all numbers of the text
    python3 check.py --chart  also writes chart.csv, the points of the chart

The hydrogen line (Brackett alpha, 4.052 micrometers) gets one height for all visits of a star, as a share of the light beside it.
Rules, fixed before the comparison stars were judged:
  level       from 3.90-3.98 and 4.12-4.18 micrometers, each visit with its own level and slope
  "line"      at least 5 errors, at least 0.08, and 3 errors above the strongest of four empty places beside the star
  "no line"   the 95 percent upper limit lies below 0.08
  "can't tell"  all else
"""
import csv
import math
import sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).parent
FLOOR = 0.03                              # every light value is given at least 3 percent error
WIDTH = 0.0149                            # half width and place of the line on SPHEREx's own scale, as measured on nebulae
AT = 4.0523 - 0.0011
LEVEL = ((3.90, 3.98), (4.12, 4.18))
SECOND = dict(at=4.6538 - 0.0013, width=0.0150, level=((4.56, 4.61), (4.70, 4.74)), detector="6")       # the line at 4.654, no vote
FIRST = dict(at=AT, width=WIDTH, level=LEVEL, detector="5")
wrong = []


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def say(what, counted, text):
    ok = str(counted) == str(text)
    if not ok:
        wrong.append(what)
    print("%-6s%s: %s%s" % ("" if ok else "WRONG", what, counted, "" if ok else " (the text says %s)" % text))


def shape(x, q):
    return math.exp(-0.5 * abs((x - q["at"]) / q["width"]) ** 3.07)


def split(days, gap=25):
    """number of the visit for each day; a gap of more than 25 days begins a new one"""
    order = sorted(range(len(days)), key=lambda i: days[i])
    v, k = [0] * len(days), 0
    for a, b in zip(order, order[1:]):
        k += days[b] - days[a] > gap
        v[b] = k
    return v


def solve(rows, visits, keep):
    """the height that fits best, its error, and the error's stretch"""
    parts = []
    for k in keep:                        # sums for each visit, so that every trial height costs only a few steps
        s = [[0.0] * 3 for _ in range(3)] + [[0.0] * 2 for _ in range(2)] + [0.0]
        for (x, y, e, p), v in zip(rows, visits):
            if v != k:
                continue
            w, u = 1 / e ** 2, (x - 4.05) / 0.05
            for i, f in enumerate((1, u, u * u)):
                for j in range(3):
                    s[i][j] += w * f * p ** j
            for i, f in enumerate((1, u)):
                for j in range(2):
                    s[3 + i][j] += w * f * y * p ** j
            s[5] += w * y * y
        parts.append(s)
    heights = [-0.6 + 0.004 * i for i in range(2151)]
    chi = []
    for h in heights:
        total = 0.0
        for s in parts:
            a, b, c = (t[0] + 2 * h * t[1] + h * h * t[2] for t in s[:3])
            d, e = (t[0] + h * t[1] for t in s[3:5])
            total += s[5] - (c * d * d - 2 * b * d * e + a * e * e) / (a * c - b * b)
        chi.append(total)
    best = min(range(len(chi)), key=chi.__getitem__)
    n = sum(v in keep for v in visits) - 2 * len(keep) - 1
    f = max(1.0, chi[best] / max(n, 1))
    near = [h for h, q in zip(heights, chi) if q < chi[best] + f]
    return heights[best], max((near[-1] - near[0]) / 2, 0.004), math.sqrt(f)


def invert(m):
    n = len(m)
    a = [r[:] + [float(i == j) for j in range(n)] for i, r in enumerate(m)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[p] = a[p], a[i]
        a[i] = [z / a[i][i] for z in a[i]]
        for r in range(n):
            if r != i:
                a[r] = [z - a[r][i] * t for z, t in zip(a[r], a[i])]
    return [r[n:] for r in a]


def empty_place(points):
    """light of a line at a place without a star, in millijansky: (height, error)"""
    v = split([p[0] for p in points])
    use = [k for k in range(max(v) + 1) if any(a == k and p[3] >= 0.3 for a, p in zip(v, points)) and any(a == k and p[3] < 0.02 for a, p in zip(v, points))]
    if not use:
        return None
    rows = [([p[3]] + [float(a == k) for k in use], p[1], 1 / p[2] ** 2) for a, p in zip(v, points) if a in use]
    n = len(use) + 1
    inv = invert([[sum(w * b[i] * b[j] for b, _, w in rows) for j in range(n)] for i in range(n)])
    right = [sum(w * b[i] * y for b, y, w in rows) for i in range(n)]
    co = [sum(inv[i][j] * right[j] for j in range(n)) for i in range(n)]
    left = sum(w * (y - sum(c * z for c, z in zip(co, b))) ** 2 for b, y, w in rows)
    return co[0], math.sqrt(inv[0][0] * max(1.0, left / max(len(rows) - n, 1)))


def judge(rows, q=FIRST, flagged=True):
    """rows of light.csv of one star -> word, height, error and how many pictures"""
    rows = [r for r in rows if r["detector"] == q["detector"]]
    x = lambda r: float(r["micrometers"])
    beside = lambda r: any(a <= x(r) <= b for a, b in q["level"])
    near = [r for r in rows if abs(x(r) - q["at"]) < 0.05]
    if not near or sum(not r["light_mJy"] for r in near) > len(near) / 2:
        return dict(word="can't tell", height=None)
    good = [r for r in rows if r["light_mJy"] and (beside(r) or shape(x(r), q) >= 0.02) and (flagged or r["overflow_flag"] == "0")]
    if len(good) < 4:
        return dict(word="can't tell", height=None)
    pts = [(x(r), float(r["light_mJy"]), math.hypot(float(r["error_mJy"]), FLOOR * abs(float(r["light_mJy"]))), shape(x(r), q)) for r in good]
    v = split([float(r["day_mjd"]) for r in good])
    on = lambda k: sum(a == k and p[3] >= 0.3 for a, p in zip(v, pts))
    off = lambda k: [p[1] for a, p in zip(v, pts) if a == k and p[3] < 0.02]
    keep = [k for k in range(max(v) + 1) if on(k) and len(off(k)) >= 2]
    if not keep or sum(a in keep for a in v) < 4:
        return dict(word="can't tell", height=None)
    h, err, _ = solve(pts, v, keep)
    upper = h + 1.645 * err
    word = "line" if h >= 5 * err and h >= 0.08 else "no line" if upper < 0.08 else "can't tell"
    level = sum(median(off(k)) for k in keep) / len(keep)
    if word == "line":
        places = []
        for k in range(1, 5):
            p = [(float(r["day_mjd"]), float(r["empty%d_mJy" % k]), max(float(r["empty%d_error" % k]), 0.05), shape(x(r), q))
                 for r in rows if r["empty%d_mJy" % k] and (shape(x(r), q) >= 0.02 or beside(r))]
            z = empty_place(p) if len(p) >= 4 else None
            if z:
                places.append(z)
        top = max(places, default=None)
        if top is None or h * level - top[0] < 3 * math.hypot(err * level, top[1]):
            word = "can't tell"
    flags = [r["overflow_flag"] == "1" for r in good]
    return dict(word=word, height=h, error=err, upper=upper, online=sum(on(k) for k in keep), flagged=sum(flags),
                online_unflagged=sum(p[3] >= 0.3 and not f and a in keep for p, f, a in zip(pts, flags, v)),
                points=[(p[0], p[1] / median(off(a)), a) for p, a in zip(pts, v) if a in keep])


def single(rows):
    """height of the line in each picture on it, against a straight line through the level of the same visit"""
    rows = [r for r in rows if r["detector"] == "5" and r["light_mJy"]]
    v, found = split([float(r["day_mjd"]) for r in rows]), []
    for k in sorted(set(v)):
        pts = [(float(r["micrometers"]), float(r["light_mJy"])) for a, r in zip(v, rows) if a == k]
        side = [p for p in pts if any(a <= p[0] <= b for a, b in LEVEL)]
        if len(side) < 2:
            continue
        mx, my = (sum(p[i] for p in side) / len(side) for i in (0, 1))
        slope = sum((p[0] - mx) * (p[1] - my) for p in side) / sum((p[0] - mx) ** 2 for p in side)
        found += [(p[1] / (my + slope * (p[0] - mx)) - 1) / shape(p[0], FIRST) for p in pts if shape(p[0], FIRST) >= 0.3]
    return found


def hump(rows):
    """light at 4.30 micrometers (helium) over a straight line through both sides of the same visit, only pictures without the overflow flag"""
    rows = [r for r in rows if r["detector"] == "5" and r["light_mJy"] and r["overflow_flag"] == "0"]
    v, found = split([float(r["day_mjd"]) for r in rows]), []
    for k in sorted(set(v)):
        pts = [(float(r["micrometers"]), float(r["light_mJy"])) for a, r in zip(v, rows) if a == k]
        side = [p for p in pts if 4.10 <= p[0] <= 4.21 or 4.34 <= p[0] <= 4.42]
        if len(side) < 4 or min(side)[0] > 4.21 or max(side)[0] < 4.34:
            continue
        mx, my = (sum(p[i] for p in side) / len(side) for i in (0, 1))
        slope = sum((p[0] - mx) * (p[1] - my) for p in side) / sum((p[0] - mx) ** 2 for p in side)
        found += [p[1] / (my + slope * (p[0] - mx)) for p in pts if 4.284 <= p[0] <= 4.308]
    return found


def main():
    light = table("light.csv")
    stars = {}
    for r in light:
        stars.setdefault(r["star"], []).append(r)
    kind = {r["star"]: r["kind"] for r in light}
    print("The hydrogen line at 4.052 micrometers (height as a share of the level beside it)")
    J = {s: judge(r) for s, r in stars.items()}
    bare = {s: judge(r, flagged=False) for s, r in stars.items()}
    for s, j in J.items():
        b = bare[s]
        print("      %-20s %-8s %-10s %6.3f +- %.3f   %d pictures on the line   without overflow pictures: %s"
              % (s, kind[s], j["word"], j["height"], j["error"], j["online"], b["word"] if b["height"] is None else "%s %.2f +- %.2f" % (b["word"], b["height"], b["error"])))
    for s, text, word in (("MN47", "1.72 ± 0.14", "line"), ("MN90", "1.24 ± 0.17", "line"), ("MN81", "0.39 ± 0.05", "line"), ("MN39", "0.31 ± 0.07", "can't tell")):
        say(s, "%.2f ± %.2f, %s" % (J[s]["height"], J[s]["error"], J[s]["word"]), text + ", " + word)
    say("MN39 in errors", "%.1f" % (J["MN39"]["height"] / J["MN39"]["error"]), "4.7")
    say("MN47, pictures on the line", J["MN47"]["online"], 2)
    say("MN90 and MN47, pictures on the line without the overflow flag", J["MN90"]["online_unflagged"] + J["MN47"]["online_unflagged"], 0)
    for s, text in (("MN90", "2.11, 1.49, 0.76"), ("MN47", "1.67, 1.81"), ("MN39", "0.16, 0.48, 0.56, 0.67")):
        say(s + ", picture by picture", ", ".join("%.2f" % h for h in single(stars[s])), text)
    say("MN81, pictures with the flag", J["MN81"]["flagged"], 0)
    say("MN39, MN90, MN47 without flagged pictures", ", ".join(sorted({bare[s]["word"] for s in ("MN39", "MN90", "MN47")})), "can't tell")

    print("\nThe line at 4.654 micrometers (no vote)")
    for s, text in (("MN90", "0.60 ± 0.10"), ("MN47", "0.58 ± 0.11"), ("MN81", "0.06 ± 0.03"), ("MN39", "-0.03 ± 0.18")):
        j = judge(stars[s], SECOND)
        say(s, "%.2f ± %.2f" % (j["height"], j["error"]), text)

    for s, text in (("MN90", "0.60 ± 0.11, line, 0"), ("MN47", "0.58 ± 0.11, line, 0")):
        j, every = judge(stars[s], SECOND, flagged=False), judge(stars[s], SECOND)
        say(s + ", pictures without the flag, the word, flagged ones on the line", "%.2f ± %.2f, %s, %d" % (j["height"], j["error"], j["word"], every["online"] - every["online_unflagged"]), text)

    print("\nThe hump at 4.30 micrometers, where helium has a line (noticed afterwards; light over the light beside it, pictures without the flag)")
    H = {s: hump(r) for s, r in stars.items()}
    for s, text in (("MN90", "1.54, 1.55"), ("MN47", "2.08"), ("MN81", "1.00, 0.94")):
        say(s, ", ".join("%.2f" % h for h in H[s]), text)
    for name, kinds, text in (("hot stars", ("hot",), "4 stars, 1.50 to 1.75"), ("cool stars", ("cool", "rejected"), "6 stars, 0.86 to 1.30")):
        some = [H[s] for s in stars if kind[s] in kinds and H[s]]
        say(name, "%d stars, %.2f to %.2f" % (len(some), min(map(min, some)), max(map(max, some))), text)

    print("\nStars with a known answer")
    hot = [s for s in stars if kind[s] == "hot"]
    cool = [s for s in stars if kind[s] in ("cool", "rejected")]
    say("hot stars judged, with a line", "%d, %d" % (sum(J[s]["word"] != "can't tell" for s in hot), sum(J[s]["word"] == "line" for s in hot)), "8, 8")
    say("hot stars left open", sum(J[s]["word"] == "can't tell" for s in hot), 2)
    say("cool stars, with a line, left open", "%d, %d, %d" % (len(cool), sum(J[s]["word"] == "line" for s in cool), sum(J[s]["word"] == "can't tell" for s in cool)), "9, 0, 6")
    say("highest of the cool ones", "%.2f ± %.2f" % max((J[s]["height"], J[s]["error"]) for s in cool), "0.05 ± 0.11")
    say("hot stars with a line also without flagged pictures", sum(bare[s]["word"] == "line" for s in hot), 5)
    many = [s for s in cool if J[s]["flagged"] >= 9]
    say("cool stars with many flagged pictures, how many, the words", "%d, %d to %d, %s" % (len(many), min(J[s]["flagged"] for s in many), max(J[s]["flagged"] for s in many), "/".join(sorted({J[s]["word"] for s in many}))), "3, 9 to 17, no line")

    print("\nBrightness (magnitudes at 3.4 and 4.6 micrometers)")
    B = table("brightness.csv")
    num = lambda t: float(t) if t else None
    page = {s: [(float(r["year"]), num(r["mag_3.4um"]), num(r["mag_4.6um"])) for r in B if r["star"] == s and "parent page" in r["source"]] for s in ("MN39", "MN90", "MN81", "MN47")}
    ours = {s: [(float(r["year"]), num(r["mag_3.4um"]), num(r["mag_4.6um"])) for r in B if r["star"] == s and "taken off" in r["source"]] for s in page}
    show = lambda p: "%s / %s" % tuple("none" if m is None else "%.2f" % (m + 1e-6) for m in p[1:])
    for s, text in (("MN39", ("9.17 / 7.36", "8.05 / 5.93", "8.02 / 5.98", "8.42 / 6.33")), ("MN90", ("7.47 / 6.71", "7.82 / 6.90", "7.90 / 6.97", "none / 6.71")),
                    ("MN81", ("8.46 / 7.60", "8.36 / 7.48", "8.40 / 7.48", "8.41 / 7.50")), ("MN47", ("8.47 / 7.52", "8.42 / 7.42", "8.34 / 7.32", "8.49 / 7.48"))):
        for p, t in zip([page[s][-1]] + ours[s], text):
            say("%s %.1f" % (s, p[0]), show(p), t)
    old, new = page["MN39"][-1], ours["MN39"][0]
    say("MN39 brighter in August 2025 than in February 2024 by", "%.1f and %.1f" % (old[1] - new[1], old[2] - new[2]), "1.1 and 1.4")
    say("that is, times as much light", "%.1f and %.1f" % tuple(10 ** (0.4 * (old[i] - new[i])) for i in (1, 2)), "2.8 and 3.7")
    quiet = [p for p in page["MN39"] if p[0] >= 2019]
    say("MN39 from 2019 to 2024", "%.1f to %.1f and %.1f to %.1f" % (min(p[1] for p in quiet), max(p[1] for p in quiet), min(p[2] for p in quiet), max(p[2] for p in quiet)), "8.9 to 9.2 and 7.1 to 7.4")
    say("MN39 in 2010", show(page["MN39"][0]), "8.18 / 6.31")
    say("MN47 in 2010", show(page["MN47"][0]), "7.90 / 6.99")
    second = [r for r in table("mn39_second_measurement.csv") if float(r["day_mjd"]) < 61000]
    near = [min(second, key=lambda r: abs(float(r["micrometers"]) - m)) for m in (3.35, 4.60)]
    say("MN39, second measurement", "%.1f and %.1f" % tuple(o - float(r["magnitude"]) for o, r in zip(old[1:], near)), "1.1 and 1.2")
    say("that is, times as much light", "%.1f and %.1f" % tuple(10 ** (0.4 * (o - float(r["magnitude"]))) for o, r in zip(old[1:], near)), "2.7 and 3.1")
    faintest = [max(p[i] for p in page["MN90"][1:]) for i in (1, 2)]
    say("MN90 below its faintest NEOWISE visit, at most", "%.1f and %.1f" % tuple(max(p[i] for p in ours["MN90"] if p[i]) - faintest[i - 1] for i in (1, 2)), "0.4 and 0.3")
    say("MN90's rise in 2026 at 4.6", "%.2f" % (ours["MN90"][1][2] - ours["MN90"][2][2]), "0.26")
    for band, text in (("3.35um allwise_3.4um", "5 stars, 0.06, scatter 0.09, at most 0.13"), ("4.60um allwise_4.6um", "7 stars, 0.15, scatter 0.06, at most 0.12")):
        a, b = band.split()
        d = [float(r["spherex_" + a]) - float(r[b]) for r in table("comparison_stars.csv") if r["spherex_" + a]]
        m = median(d)
        say("comparison stars fainter in SPHEREx, " + a, "%d stars, %.2f, scatter %.2f, at most %.2f" % (len(d), m, 1.4826 * median(abs(z - m) for z in d), max(abs(z - m) for z in d)), text)

    print("\nIce in front of MN39 (light at 4.26 micrometers against the same star's light beside the ice within 30 days)")
    ice = table("ice.csv")
    for s, text in (("MN39", 87), ("red star 94 arcsec from MN39", 85), ("red star 158 arcsec from MN39", 54)):
        rows = [(float(r["day_mjd"]), float(r["micrometers"]), float(r["millijansky"])) for r in ice if r["star"] == s]
        left = []
        for day, x, y in rows:
            if 4.250 <= x <= 4.272:
                side = [r[2] for r in rows if abs(r[0] - day) < 30 and (4.10 <= r[1] <= 4.21 or 4.31 <= r[1] <= 4.42)]
                left += [y / median(side)] if side else []
        say("%s, percent taken" % s, round(100 * (1 - median(left))), text)
    rows = [(float(r["day_mjd"]), float(r["micrometers"]), float(r["millijansky"])) for r in ice if r["star"] == "MN39"]
    v = split([r[0] for r in rows])
    left = []
    for k in set(v):
        here = [r for a, r in zip(v, rows) if a == k]
        side = [r[2] for r in here if 4.55 <= r[1] <= 4.62 or 4.72 <= r[1] <= 4.80]
        left += [r[2] / median(side) for r in here if 4.66 <= r[1] <= 4.69 and side]
    say("MN39 at 4.67 micrometers, percent taken", 10 * round(10 * (1 - median(left))), 50)

    if "--chart" in sys.argv:
        with open(HERE / "chart.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["micrometers", "light_over_level", "star"])
            for s in ("MN47", "MN90", "MN81", "MN39"):
                w.writerows(["%.4f" % a, "%.3f" % b, s] for a, b, _ in sorted(J[s]["points"]))
    print("\n" + ("DON'T AGREE: " + "; ".join(wrong) if wrong else "All numbers agree."))


if __name__ == "__main__":
    main()
