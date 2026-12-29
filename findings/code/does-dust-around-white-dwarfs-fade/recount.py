"""Counts the falls and rises again from the attached visits, and works out what chance does.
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


if __name__ == "__main__":
    L = load()
    print("Paper: falls %d, rises %d, skew %+.2f" % (PAPER_FALLS, PAPER_RISES, skew(PAPER_RISES, PAPER_FALLS)))
    print("  its skew with one star left out runs from -0.53 to -0.22, so its error is at least %.2f" % math.sqrt(50 / 51 * (0.15**2 + 0.16**2)))
    print("\nOur count, 51 stars")
    N = {n: pairs(v) for n, v in L.items()}
    line("error from the scatter (the one we chose)", list(N.values()))
    line("error from the single exposures", [pairs(v, error=lambda x: x[2]) for v in L.values()])
    line("the larger of both", [pairs(v, error=lambda x: max(x[2], x[3])) for v in L.values()])
    line("error from the scatter, camera drift taken out", [pairs(v, 4, lambda x: x[5]) for v in L.values()])
    line("without the visits of 2010 and 2011", [pairs([x for x in v if x[0] > 56000]) for v in L.values()])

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
