"""Counts the numbers of the entry again from the tables beside it. Plain Python 3, no packages, a second or two."""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(what, found, expected, slack=0):
    good = abs(found - expected) <= slack
    print("%-5s %s: %s" % ("ok" if good else "WRONG", what, round(found, 6) if isinstance(found, float) else found))
    if not good:
        raise SystemExit("expected %s" % expected)


def limits(k, n):
    """The shares in 100 between which k of n is no surprise (95 in 100, Clopper and Pearson)."""
    def up_to(j, p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(j + 1))

    def solve(test):
        a, b = 0.0, 1.0
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if test(m) else (a, m)
        return 100 * a
    return (solve(lambda p: 1 - up_to(k - 1, p) < 0.025) if k else 0.0), solve(lambda p: up_to(k, p) > 0.025)


def by_lot(hits, stars, drawn):
    """Chance of 0, 1, 2 ... hits among the drawn stars, if the hits are spread by lot over all stars."""
    return [math.comb(hits, i) * math.comb(stars - hits, drawn - i) / math.comb(stars, drawn) if i <= drawn and drawn - i <= stars - hits else 0.0 for i in range(hits + 1)]


ALL, CHECKS, KNOWN, TURN = read("all-stars.csv"), read("nameless-checks.csv"), read("known-flickering-stars.csv"), read("turning-check.csv")
STARS = [r for r in read("stars-11.csv") if r["counted"] == "yes"]
JUDGED = [r for r in ALL if not r["left_out"] and int(r["good_sectors"]) >= 2]
PATTERN = [r for r in JUDGED if r["group"] != "ordinary"]
ORDINARY = [r for r in JUDGED if r["group"] == "ordinary"]
ORDINARY_HITS = {r["tic"] for r in ORDINARY if r["counts"] == "yes"}
ELEVEN = {r["tic"] for r in PATTERN if r["counts"] == "yes"}
g = sorted(float(r["g_magnitude"]) for r in JUDGED)
MIDDLE = (g[len(g) // 2 - 1] + g[len(g) // 2]) / 2
layer = lambda r: (float(r["g_magnitude"]) > MIDDLE, float(r["color_bp_rp"]) > 0.5)


def plain(finds):
    """One-sided Fisher test: so many finds or more among the pattern stars by lot."""
    n = len(finds) + len(ORDINARY_HITS)
    return sum(by_lot(n, len(JUDGED), len(PATTERN))[len(finds):])


def layers(finds):
    """The same, but mixed only among stars alike in brightness and color."""
    total = [1.0]
    for k in {layer(r) for r in JUDGED}:
        inside = [r for r in JUDGED if layer(r) == k]
        one = by_lot(sum(r["tic"] in finds or r["tic"] in ORDINARY_HITS for r in inside), len(inside), sum(r["group"] != "ordinary" for r in inside))
        total = [sum(total[i] * one[n - i] for i in range(len(total)) if 0 <= n - i < len(one)) for n in range(len(total) + len(one) - 1)]
    return sum(total[len(finds):])


print("1. HOW MANY FLICKER (range that holds in 95 of 100 cases)")
check("pattern stars, the 60 and the weaker ones", sum(r["group"] != "ordinary" for r in ALL), 240)
check("left out before the look", sum(bool(r["left_out"]) for r in ALL), 16)
for title, rows, stars, hits in (
        ("with the pattern", PATTERN, 138, 11),
        ("of the 60", [r for r in PATTERN if "60" in r["group"]], 35, 2),
        ("of the weaker ones", [r for r in PATTERN if "weaker" in r["group"]], 103, 9),
        ("on none of the lists of odd stars asked", [r for r in PATTERN if r["suspected_as_odd_before"] == "no"], 75, 8),
        ("on such a list", [r for r in PATTERN if r["suspected_as_odd_before"] == "yes"], 63, 3),
        ("ordinary", ORDINARY, 262, 1),
        ("bluer, with the pattern", [r for r in PATTERN if float(r["color_bp_rp"]) <= 0.5], 73, 6),
        ("bluer, ordinary", [r for r in ORDINARY if float(r["color_bp_rp"]) <= 0.5], 116, 0),
        ("redder, with the pattern", [r for r in PATTERN if float(r["color_bp_rp"]) > 0.5], 65, 5),
        ("redder, ordinary", [r for r in ORDINARY if float(r["color_bp_rp"]) > 0.5], 146, 1)):
    n = sum(r["counts"] == "yes" for r in rows)
    print("   %-41s %2d of %3d = %4.1f in 100 (%.1f to %.1f)" % ((title, n, len(rows), 100 * n / len(rows)) + limits(n, len(rows))))
    if (n, len(rows)) != (hits, stars):
        raise SystemExit("WRONG %s: expected %d of %d" % (title, hits, stars))

print("\n2. BY CHANCE")
check("11 of 138 against 1 of 262, one-sided", plain(ELEVEN), 0.000053, 0.000001)
check("the same among stars alike in brightness and color", layers(ELEVEN), 0.000086, 0.000001)
early = [sum(r["answer"] == "flickers" for r in rows) for rows in (PATTERN, ORDINARY)]
check("before anything was struck, with the pattern", early[0], 14)
check("before anything was struck, ordinary", early[1], 3)
check("14 of 138 against 3 of 262, one-sided", sum(by_lot(sum(early), len(JUDGED), len(PATTERN))[early[0]:]), 0.000050, 0.000001)
check("without BD+30 4868, 10 of 138 against 1 of 262", plain(ELEVEN - {"305927289"}), 0.000148, 0.000001)
seen = lambda which: {r["tic"] for r in CHECKS if r["check"] == which and r["what"] == "star" and r["seen"] == "yes"}
BOTH = ELEVEN & seen("first") & seen("last")
name = {r["tic"]: r["star"] for r in STARS}
check("stars that both checks name with the same strongest beat", len(BOTH), 7)
check("7 of 138 against 1 of 262, one-sided", plain(BOTH), 0.0030, 0.00005)
check("the same among stars alike in brightness and color", layers(BOTH), 0.0039, 0.00005)
worse = 0
for t in sorted(BOTH, key=lambda t: name[t]):
    p = layers(BOTH - {t})
    worse += p >= 0.01
    print("   without %-15s %.4f  %s" % (name[t], p, "holds" if p < 0.01 else "would miss the limit of 0.01"))
check("stars without which the limit would be missed", worse, 4)

print("\n3. THE CHECKS WITHOUT NAMES")
for which, found, ordinary in (("first", 4, 15), ("last", 8, 30)):
    rows = [r for r in CHECKS if r["check"] == which]
    laid, none = [r for r in rows if r["what"] == "laid in"], [r for r in rows if r["what"] == "ordinary"]
    check("%s check, planted beats found of %d (7 needed)" % (which, len(laid)), sum(r["seen"] == "yes" for r in laid), found)
    check("%s check, ordinary stars" % which, len(none), ordinary)
    check("%s check, ordinary stars called" % which, sum(bool(r["answer_mhz"]) for r in none), 0)
second = {r["tic"] for r in CHECKS if r["check"] == "last" and r["seen"] == "as a second beat"}
check("of the 11, seen in the last check as strongest or second beat", len(ELEVEN & (seen("last") | second)), 11)
check("known flickering stars found again, of 21", sum(r["answer"] == "flickers" and float(r["off_a_published_beat_mhz"]) <= 0.05 for r in KNOWN), 20)

print("\n4. THE BEATS")
for r in STARS:
    f = float(r["beat_mhz"])
    print("   %-15s %.4f thousandths of a hertz = every %5.2f minutes, or every %.2f%s" % (r["star"], f, 1000 / f / 60, 1000 / (5 - f) / 60, "  (settled: the first)" if r["two_minute_recording"].endswith(("true ones", "true one")) else ""))
    if abs(1000 / f / 60 - float(r["minutes"])) > 0.0051:
        raise SystemExit("WRONG minutes of " + r["star"])
check("stars that may beat at the mirror rate", sum(r["two_minute_recording"].startswith("none") for r in STARS), 9)

print("\n5. TURNING TIMES")
slow = [float(r["strongest_slow_period_days"]) for r in ORDINARY]
fits = lambda days, turn: abs(days / turn - 1) < 0.1 or abs(2 * days / turn - 1) < 0.1
chance, n = 1.0, 0
for r in STARS:
    b = sorted(map(float, r["beats_of_the_last_check_mhz"].split()))
    if len(b) == 3 or r["tic"] == "305927289":
        turn = 1000 / 86400 / ((b[-1] - b[0]) / (len(b) - 1))
        share = sum(fits(d, turn) for d in slow) / len(slow)
        spots, again = float(r["slow_period_days"]), float(r["slow_period_of_the_check_days"])
        print("   %-15s steps %s: one turn in %.2f days. Spots: %.2f, second measurer: %.2f. Of the ordinary stars %.1f in 100 fall there" % (r["star"], " ".join("%.4f" % (y - x) for x, y in zip(b, b[1:])), turn, spots, again, 100 * share))
        if not (fits(spots, turn) and fits(again, turn)):
            raise SystemExit("WRONG: the times of %s don't fit within 10 in 100" % r["star"])
        if len(b) == 3:
            chance, n = chance * share, n + 1
check("stars with three beats at equal steps", n, 4)
check("chance that all four fit by accident", chance, 0.00001, 0.000001)
for kind, needed, found in (("known", 5, 8), ("laid in", 4, 4)):
    rows = [r for r in TURN if r["kind"] == kind]
    check("second measurer, %s turning times found of %d (%d needed)" % (kind, len(rows), needed), sum(r["fits_expected_time_or_its_half"] == "yes" for r in rows), found)
print("\nAll numbers fit.")
