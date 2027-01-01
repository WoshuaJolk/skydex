"""Prints every count on the page from galaxies.csv. Offline, standard library only."""
import csv, os, math
G = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "galaxies.csv"))))
def cdf(k, n, p): return sum(math.comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k + 1))
def edge(f):
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) else (a, m)
    return a
def share(k, n): return "%d of %d = %.1f percent (95%%: %.1f to %.1f)" % (k, n, 100 * k / n, 100 * edge(lambda p: 1 - cdf(k - 1, n, p) < 0.025), 100 * edge(lambda p: cdf(k, n, p) > 0.025))
W = {}
for g in G: W[g["word"]] = W.get(g["word"], 0) + 1
print("galaxies", len(G), W)
judged = [g for g in G if g["word"] != "cannot say"]
y = sorted(float(g["years"]) for g in judged)
print("judged", len(judged), "| years between: least %.0f, middle %.0f, most %.0f" % (y[0], y[len(y) // 2], y[-1]))
k = W["gone"] + W["mostly gone"]
print("gone or mostly gone:", share(k, len(judged)))
print("with the two seen off center:", share(k + W["weaker, fiber off center"], len(judged)))
far = [g for g in G if g["fibers_apart_arcsec"] and float(g["fibers_apart_arcsec"]) > 0.4]
print("fibers more than 0.4 arcsec apart:", len(far), [g["word"] for g in far])
print("still there, but a wing of the narrow lines is not ruled out:", sum(g["narrow_line_wing_not_ruled_out"] == "yes" for g in G))
no = [g for g in G if g["why_not"].startswith("our first")]
print("no sure broad line in SDSS in our first fit:", len(no), "| second analysis finds it in DESI in", sum(g["second_analysis_word"] == "still there" for g in no))
