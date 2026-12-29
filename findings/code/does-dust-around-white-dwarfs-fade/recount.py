"""Part 1: averages the change of 38 dusty stars in ten years, one vote for each star (ten_years.csv).
Part 2: counts the falls and rises again from the attached visits (visits.csv), and works out what chance does.
Plain Python 3, no packages.   usage: python3 recount.py   (about 20 seconds; the last part plants invented fades)"""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
LEFT_OUT = "0145+234"  # as in the paper: it was found by a sudden brightening
PAPER_FALLS, PAPER_RISES = 786, 537


def load():
    stars = {}
    for r in csv.DictReader(open(os.path.join(HERE, "visits.csv"), newline="")):
        v = [float(r[k]) for k in ("day", "light_mJy", "error_a_mJy", "error_b_mJy", "corrected_light_mJy", "corrected_error_b_mJy")]
        stars.setdefault(r["star"], []).append(v)
    return {n: sorted(v) for n, v in stars.items() if n != LEFT_OUT}


def pairs(v, light=1, error=lambda x: x[3]):
    "rises and falls larger than three times their error, over all pairs of visits of one star"
    rises = falls = 0
    for i, a in enumerate(v):
        for b in v[i + 1:]:
            change, e = b[light] - a[light], math.hypot(error(a), error(b))
            rises += change > 3 * e
            falls += change < -3 * e
    return rises, falls


def skew(rises, falls):
    return 2 * (rises - falls) / (rises + falls)


def by_lot(leans):
    """Each star's light is run forward or backward by lot, which swaps its rises and falls. Exact, over all possible draws:
    how many of 100 lean at least as much in either direction, and how many at least as much toward falls."""
    way = {0: 1.0}
    for x in (abs(l) for l in leans if l):
        new = {}
        for s, p in way.items():
            for t in (s + x, s - x):
                new[t] = new.get(t, 0) + p / 2
        way = new
    total = sum(leans)
    return 100 * sum(p for s, p in way.items() if abs(s) >= abs(total) - 1e-9), 100 * sum(p for s, p in way.items() if s <= total + 1e-9)


def line(name, count):
    rises, falls = sum(c[0] for c in count), sum(c[1] for c in count)
    both, down = by_lot([r - f for r, f in count])
    print("  %-46s falls %4d  rises %4d  skew %+.2f  by lot %4.1f of 100, only toward falls %4.1f" % (name, falls, rises, skew(rises, falls), both, down))


def average(stars):
    """Average change, its error, and how much the stars really differ. Each star weighs 1 / (its error squared + the difference
    between stars squared). That difference is the one of 101 values that fits the stars best (restricted likelihood)."""
    best = None
    for u in [0.0] + [0.3 * (100 / 0.3) ** (i / 99) for i in range(100)]:  # percent
        w = [1 / (e * e + u * u) for _, e in stars]
        m = sum(a * b for a, (b, _) in zip(w, stars)) / sum(w)
        fit = -0.5 * (sum(a * (b - m) ** 2 - math.log(a) for a, (b, _) in zip(w, stars)) + math.log(sum(w)))
        if best is None or fit > best[0]:
            best = fit, m, sum(w) ** -0.5, u
    return best[1:]


def ten_years():
    T = list(csv.DictReader(open(os.path.join(HERE, "ten_years.csv"), newline="")))
    for r in T:
        r["b"], r["e"] = float(r["change_percent"]), float(r["error_percent"])
    say = lambda name, part: print("  %-46s %2d stars  %+.1f +- %.1f" % ((name, len(part)) + average([(r["b"], r["e"]) for r in part])[:2]))
    print("Change of all light at 3.4 micrometers in ten years, percent")
    say("all", T)
    m, s, u = average([(r["b"], r["e"]) for r in T])
    print("  range (95 in 100) %+.1f to %+.1f; the stars really differ by about %.0f percent" % (m - 1.96 * s, m + 1.96 * s, u))
    say("the sharpest measurements", [r for r in T if r["sharp"] == "yes"])
    pull = sorted(T, key=lambda r: abs(r["b"] - m) / (r["e"] ** 2 + u * u))
    say("without the three that pull the average hardest", pull[:-3])
    print("    these three: " + ", ".join("%s %+.0f +- %.0f" % (r["star"], r["b"], r["e"]) for r in pull[-3:]))
    say("with gas", [r for r in T if r["gas"] == "yes"])
    say("without gas", [r for r in T if r["gas"] != "yes"])
    say("without a close neighbor", [r for r in T if r["close_neighbor"] != "yes"])
    sure = [r for r in T if abs(r["b"]) > 3 * r["e"]]
    print("  fainter %d, brighter %d; by more than three errors: fainter %d, brighter %d" % (sum(r["b"] < 0 for r in T), sum(r["b"] > 0 for r in T), sum(r["b"] < 0 for r in sure), sum(r["b"] > 0 for r in sure)))


if __name__ == "__main__":
    ten_years()
    L = load()
    print("\nCount of falls and rises\nPaper: falls %d, rises %d, skew %+.2f" % (PAPER_FALLS, PAPER_RISES, skew(PAPER_RISES, PAPER_FALLS)))
    print("  its skew with one star left out runs from -0.53 to -0.22, so its error is at least %.2f" % math.sqrt(50 / 51 * (0.15**2 + 0.16**2)))
    print("\nOur count, 51 stars")
    N = {n: pairs(v) for n, v in L.items()}
    # Six readings of the error. NASA's correction multiplies light and error of a visit by the same factor, x[4] / x[1].
    SIX = {"error from the scatter (the one we chose)": (1, lambda x: x[3]), "error from the single exposures": (1, lambda x: x[2]), "the larger of both": (1, lambda x: max(x[2], x[3]))}
    SIX.update({"scatter, camera drift taken out": (4, lambda x: x[5]), "exposures, camera drift taken out": (4, lambda x: x[2] * x[4] / x[1]), "larger of both, camera drift taken out": (4, lambda x: max(x[2] * x[4] / x[1], x[5]))})
    P = {k: {n: pairs(v, *way) for n, v in L.items()} for k, way in SIX.items()}
    for k in SIX:
        line(k, list(P[k].values()))
    line("without the visits of 2010 and 2011", [pairs([x for x in v if x[0] > 56000]) for v in L.values()])

    magnitude = {r["star"]: float(r["magnitude"]) for r in csv.DictReader(open(os.path.join(HERE, "stars.csv"), newline=""))}
    faint = [n for n in L if magnitude[n] >= 16]
    print("\nJoined with the pictures of 2010 and 2011, stars at magnitude 16 or fainter seem to brighten")
    line("only these %d" % len(faint), [N[n] for n in faint])
    joined = sum(b[1] - a[1] > 3 * math.hypot(a[3], b[3]) for n in faint for a in L[n] for b in L[n] if a[0] < 56000 < b[0])
    print("  of their rises %d join an early picture with a later one" % joined)
    print("\nWhat is left without them. A drift of the later pictures toward falls is still in here")
    for k, way in SIX.items():
        line(k, [P[k][n] for n in L if magnitude[n] < 16])
    chances = lambda f: " ".join("%.0f" % by_lot([r - q for r, q in f(k, way)])[0] for k, way in SIX.items())
    print("By lot, of 100, in the same six readings")
    print("  with the line at magnitude 16.1:              ", chances(lambda k, way: [P[k][n] for n in L if magnitude[n] < 16.1]))
    print("  line at 16, and without 2010 and 2011:        ", chances(lambda k, way: [pairs([x for x in L[n] if x[0] > 56000], *way) for n in L if magnitude[n] < 16]))
    factors = [(x[0], x[4] / x[1]) for v in L.values() for x in v if x[0] > 56000]
    mx, my = (sum(x[i] for x in factors) / len(factors) for i in (0, 1))
    print("NASA's correction takes %.1f percent in ten years out of the later pictures" % (365250 * sum((d - mx) * (c - my) for d, c in factors) / sum((d - mx) ** 2 for d, c in factors)))

    U, D = sum(c[0] for c in N.values()), sum(c[1] for c in N.values())
    one_out = [skew(U - r, D - f) for r, f in N.values()]
    n, m = len(one_out), sum(one_out) / len(one_out)
    print("\nSkew with one star left out: %.2f to %.2f; error from this: %.2f" % (min(one_out), max(one_out), math.sqrt((n - 1) / n * sum((x - m) ** 2 for x in one_out))))
    R, c = random.Random(1), []
    for _ in range(20000):
        s = R.choices(list(N.values()), k=n)
        c.append(skew(sum(x[0] for x in s), sum(x[1] for x in s)))
    m = sum(c) / len(c)
    print("Error from drawing 51 stars by lot, 20,000 times: %.2f" % math.sqrt(sum((x - m) ** 2 for x in c) / len(c)))
    print("Stars with more falls %d, more rises %d, equal %d" % (sum(f > r for r, f in N.values()), sum(r > f for r, f in N.values()), sum(r == f for r, f in N.values())))
    print("One vote for each star: %.0f of 100" % by_lot([(r > f) - (f > r) for r, f in N.values()])[0])
    rich, s, k = sorted((r + f for r, f in N.values()), reverse=True), 0, 0
    while s < (U + D) / 2:
        s, k = s + rich[k], k + 1
    print("Half of all %d pairs come from %d stars" % (U + D, k))
    order = sorted(N.values(), key=sum, reverse=True)
    for name, part in (("These %d stars" % k, order[:k]), ("The other %d" % (n - k), order[k:])):
        print("  %s: falls %d, rises %d" % (name, sum(f for r, f in part), sum(r for r, f in part)))

    print("\nPairs we lack: %d falls, %d rises" % (PAPER_FALLS - D, PAPER_RISES - U))
    weak = ["1018+410", "J1221+1245", "J0644-0352", "J1931+0117", "J0006+2858"]  # beside a neighbor, nearly lost in our reading
    M = dict(N)
    M.setdefault("J0006+2858", (0, 0))
    extra = (PAPER_FALLS - D) - (PAPER_RISES - U)
    for k in (1, 2, 4, 5):
        print("  their %d extra falls put on %d of the nearly lost stars: by lot %.0f of 100, only toward falls %.0f" % ((extra, k) + by_lot([r - f - (extra / k if n in weak[:k] else 0) for n, (r, f) in M.items()])))
    print("  the same without the pairs of the faint stars, by lot, of 100, in the six readings")
    for part in (weak[2:3], weak[2:4], weak[2:], weak):
        out = []
        for k in SIX:
            rises, falls = sum(c[0] for c in P[k].values()), sum(c[1] for c in P[k].values())
            lean = {n: r - f for n, (r, f) in P[k].items() if n not in faint}
            for n in part:
                lean[n] = lean.get(n, 0) - ((PAPER_FALLS - falls) - (PAPER_RISES - rises)) / len(part)
            out.append(by_lot(list(lean.values()))[0])
        print("    put on %d: " % len(part) + " ".join("%.1f" % x for x in out))

    print("\nInvented fades of all light, each star first turned around by lot (200 tries each)")
    for fade in (0.0, 0.05, 0.10):
        hint = shown = 0
        for _ in range(200):
            C = []
            for v in L.values():
                w = [(x[0], x[1], 0, x[3]) for x in v]
                if R.random() < 0.5:
                    w = [(v[0][0] + v[-1][0] - x[0], x[1], 0, x[3]) for x in reversed(w)]
                mid = sum(x[0] for x in w) / len(w)
                C.append(pairs([(d, y * (1 - fade * (d - mid) / 3652.5), 0, e) for d, y, _, e in w]))
            p, toward = by_lot([r - f for r, f in C])[0], sum(r - f for r, f in C) < 0
            hint, shown = hint + (p < 5 and toward), shown + (p < 0.27 and toward)
        print("  %2.0f%% in ten years: at least a hint in %.0f of 100, shown in %.0f" % (100 * fade, hint / 2, shown / 2))
