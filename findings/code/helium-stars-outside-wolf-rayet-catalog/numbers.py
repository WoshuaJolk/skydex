"""Recounts the numbers of the entry from stars.csv and candidates.csv. Plain Python 3, no packages. Run it inside this folder or from the top of the repository."""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
num = lambda v: float(v) if v not in ("", None) else float("nan")


def tail(k, n, p):
    "chance of k or fewer out of n"
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))


def solve(f):
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) > 0 else (a, m)
    return (a + b) / 2


def span(k, n):
    "range for 95 in 100 (Clopper and Pearson)"
    lo = 0.0 if k == 0 else solve(lambda p: 0.025 - (1 - tail(k - 1, n, p)))
    hi = 1.0 if k == n else solve(lambda p: tail(k, n, p) - 0.025)
    return 100 * lo, 100 * hi


def rule(r):
    "both lines of helium, as fixed before; the test 'without any one picture' needs the single pictures and isn't repeated here"
    x, e, y, d = (num(r[k]) for k in ("at_4.763", "error_4", "at_3.09", "error_3"))
    enough = all(int(r[k] or 0) >= 2 for k in ("pictures_4", "visits_4", "pictures_3", "visits_3"))
    lines = x >= 0.10 and x >= 3 * e and y >= 0.05 and y >= 2 * d
    alike = y + 2 * d >= 0.3 * (x - 2 * e) and y - 2 * d <= 3 * (x + 2 * e)
    return enough and lines and alike


S = read("stars.csv")
judged = [r for r in S if r["word"] != "not judged"]
clear = [r for r in S if r["word"] == "clear"]
hydrogen = [r for r in clear if r["kind"] == "hydrogen"]
print("stars of the right colors", len(S), "| judged", len(judged), "| clear", len(clear), "| of these stronger in hydrogen", len(hydrogen), "| left", len(clear) - len(hydrogen))
print("the values of all clear stars fulfill the rule:", all(rule(r) for r in clear), "| judged stars whose values do, too, but that fail without one picture:", sum(rule(r) for r in judged if r["word"] != "clear"))
for a, b in ((2, 3), (3, 4), (4, 5), (5, 99)):
    q = [r for r in judged if a <= float(r["score"]) < b]
    k = sum(r["word"] == "clear" for r in q)
    print("  color score from %d: %d of %d clear = %.0f in 100" % (a, k, len(q), 100 * k / len(q)))

C = read("candidates.csv")
print("candidates", len(C), "| brighter than Ks 11:", sum(num(r["Ks"]) < 11 for r in C), "| brighter than 11 at 3.6 micrometers:", sum(num(r["m36"]) < 11 for r in C))
print("with a real spectrum:", [(r["name"], r["real_spectrum"]) for r in C if r["real_spectrum"]])

print("known Wolf-Rayet stars found: 113 of 139 = %.0f in 100 (%.0f to %.0f)" % ((100 * 113 / 139,) + span(113, 139)))
top = solve(lambda p: tail(0, 306, p) - 0.05)
print("0 of 306 stars known as something else: at most %.2f in 100, so at most %.1f of 1,894" % (100 * top, top * 1894))
print("nebulae that pass the rule: 7 of 167 = %.1f in 100 (%.1f to %.1f)" % ((100 * 7 / 167,) + span(7, 167)))

# how many in all, brighter than 11 at 3.6 micrometers: two steps of brightness (clear, judged, known clear, known judged)
steps = [(26, 484, 18, 38), (61, 584, 20, 26)]
g = random.Random(1)
draws = sorted(sum(n * g.betavariate(k + 0.5, n - k + 0.5) / g.betavariate(c + 0.5, m - c + 0.5) for k, n, c, m in steps) for _ in range(40000))
print("Wolf-Rayet stars in our list that the catalog lacks, brighter than 11: %.0f, range about %.0f to %.0f" % (sum(k * m / c for k, n, c, m in steps), draws[1000], draws[39000]))
