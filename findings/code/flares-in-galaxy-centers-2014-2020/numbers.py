"""Recalculates the counts and limits quoted in the entry from flares.csv and slow-flares.csv. Plain Python 3, a second. Run it from anywhere."""
import csv, math, os
D = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(D, name), encoding="utf-8")))
F, S = read("flares.csv"), read("slow-flares.csv")
kind = lambda r: "torn star, published" if r["known_before"].startswith("published") else "in no list" if r["known_before"].startswith("in no") else "known to others"

print("The %d flares by our word" % len(F))
for w in dict.fromkeys(r["word"] for r in F):
    L = [r for r in F if r["word"] == w]; n = lambda k: sum(kind(r) == k for r in L)
    print("  %-48s %2d | published torn stars %d, known to others %d, in no list %2d" % (w, len(L), n("torn star, published"), n("known to others"), n("in no list")))
T = [r for r in F if "torn" in r["word"]]
print("  with one of the two torn-star words: %d = %d published + %d known to others + %d in no list" % ((len(T),) + tuple(sum(kind(r) == k for r in T) for k in ("torn star, published", "known to others", "in no list"))))

print("The steps for the slow flares")
active = lambda r: r["milliquas_type"][:1] in ("Q", "A", "K", "N", "B", "L") or r["in_liu_2019"] == "yes" or (r["w1_w2_2010"] and float(r["w1_w2_2010"]) >= .8)
a = [r for r in S if not active(r)]; b = [r for r in a if r["infrared_before"] == "quiet"]; c = [r for r in b if r["color_program"] != "supernova"]
print("  slow %d | not listed as active %d | calm in the infrared before %d | not turning red %d" % (len(S), len(a), len(b), len(c)))
print("  of these in the center %d, beside it %d, can't tell %d" % tuple(sum(r["place"] == p for r in c) for p in ("in the center", "beside it", "can't tell")))

def below(k, m): return sum(math.exp(i * math.log(m) - m - math.lgamma(i + 1)) for i in range(k + 1))      # chance of k or fewer
def highest(k):                                                                                             # largest mean that still gives k or fewer in 2.5 of 100 cases
    lo, hi = 1e-6, 500.
    for _ in range(80):
        m = (lo + hi) / 2
        if below(k, m) > .025: lo = m
        else: hi = m
    return lo
galaxies = 3314291 - .95 * 12357; years = 5.5      # the practice galaxies ran along and don't count
print("The two counts")
for n, share, sn, restless in ((1, .0073, .05, 45.02), (2, .0106, .17, 65.22)):
    L = [r for r in F if r["in_count_%d" % n] == "1"]; k = len(L); base = galaxies * years * share
    print("  count %d: %d flares, %d of them published torn stars | expected at the published rate %.1f | to take off %.0f, that is %.1f times the count (allowed: 0.1) | upper limit %.1f a year in 100,000 galaxies" % (n, k, sum(kind(r) == "torn star, published" for r in L), 3.2e-5 * base, sn + restless, (sn + restless) / k, highest(k) / base * 1e5))
print("  in both %d, in at least one %d" % (sum(r["in_count_1"] == r["in_count_2"] == "1" for r in F), sum("1" in (r["in_count_1"], r["in_count_2"]) for r in F)))

print("Second program: within 60 days %d, other day %d, can't tell %d" % tuple(sum(r["second_program"].startswith(w) for r in F) for w in ("yes, within", "yes, other", "can't")))
print("Small spectra, blind: " + ", ".join("%s %d" % (w, sum(r["small_spectra_blind"] == w for r in F)) for w in ("stays blue", "supernova", "can't tell")))
print("Beside the center by more than 2.8 errors, of the %d: " % len(T) + ", ".join("%s %.1f" % (r["galaxy"], float(r["offset_mas"]) / float(r["offset_error_mas"])) for r in T if float(r["offset_mas"]) > 2.8 * float(r["offset_error_mas"])))
print("Gaia's own class")
for name, L in (("in no list", [r for r in T if kind(r) == "in no list"]), ("published torn stars", [r for r in T if kind(r) == "torn star, published"]), ("known to others", [r for r in T if kind(r) == "known to others"]), ("all 53", F)):
    print("  %-21s %2d | active center %d, galaxy %d, supernova %d, none given %d | score for active center 0.9 or more: %d | highest score for supernova %.2f" % ((name, len(L)) + tuple(sum(r["gaia_class"] == g for r in L) for g in ("AGN", "GALAXY", "SN", "none given")) + (sum(float(r["gaia_score_active_center"]) >= .9 for r in L), max(float(r["gaia_score_supernova"]) for r in L))))
