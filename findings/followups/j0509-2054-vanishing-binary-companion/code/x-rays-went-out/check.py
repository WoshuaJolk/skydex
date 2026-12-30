"""Counts the numbers of this follow-up again from the tables beside it. Plain Python, no network, about a second:   python3 check.py"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
STAR, QUASAR = (77.377744, -20.910059), (77.379992, -20.916356)     # Gaia DR4 (2017.5); WISEA J050931.19-205458.8
STAR_MOTION = (7.862, 0.385)                                         # thousandths of an arcsecond a year (Gaia DR4)
ROSAT = (77.37334, -20.90625)                                        # 1RXS J050929.6-205422
YEAR = {"ROSAT 1990-08": 1990.65, "XMM 2009-09-14": 2009.70, "XMM 2015-03-16": 2015.20, "XMM 2018-02-17": 2018.13, "eROSITA 2020-03": 2020.20}
SECONDS = {"XMM 2009-09-14": 7.82, "XMM 2015-03-16": 6.14, "XMM 2018-02-17": 5.37, "eROSITA 2020-03": 165.0}    # exposure maps
BACKGROUND = {"XMM 2009-09-14": 0.340, "XMM 2015-03-16": 0.078}      # photons in 30 arcseconds, from the ring 60 to 120. An empty ring counts as one photon
XMM_PER_EROSITA = 0.529      # photons within 30 arcseconds per eROSITA count/s and second, from the 293 other sources
SHIFT, BLUR = 5.7, 9.0       # fixed before the look: common shift of a sweep, blur of each photon (arcseconds, each direction)
KPC = 1 / 0.673              # distance from the page's joint parallax


def table(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))


def offset(ra, dec, place):
    return (ra - place[0]) * math.cos(math.radians(place[1])) * 3600, (dec - place[1]) * 3600


def star(year):
    t = (year - 2017.5) / 3.6e6
    return STAR[0] + STAR_MOTION[0] * t / math.cos(math.radians(STAR[1])), STAR[1] + STAR_MOTION[1] * t


def middle(v, share=.5):
    v = sorted(v); k = share * (len(v) - 1); i = int(k)
    return v[i] + (k - i) * (v[min(i + 1, len(v) - 1)] - v[i])


def at_least(n, mean):
    return 1 - sum(math.exp(-mean) * mean ** i / math.factorial(i) for i in range(n))


photons = {}
for r in table("photons.csv"):
    if int(r["energy_eV"]) <= (2300 if r["look"][0] == "e" else 2000 if r["look"][0] == "X" else 2350):
        photons.setdefault(r["look"], []).append((float(r["ra_deg"]), float(r["dec_deg"])))
seen = {}
print("Places (arcseconds)")
print("  star to quasar %.1f; ROSAT's place to star %.1f, to quasar %.1f" % (math.hypot(*offset(*QUASAR, STAR)), math.hypot(*offset(*ROSAT, star(1990.65))), math.hypot(*offset(*ROSAT, QUASAR))))
for look, year in YEAR.items():
    seen[look] = [p for p in photons.get(look, []) if math.hypot(*offset(*p, star(year))) < 30]
    text = ", ".join("%.1f / %.1f" % (math.hypot(*offset(*p, star(year))), math.hypot(*offset(*p, QUASAR))) for p in seen[look])
    print("  %s: %d photons within 30 of the star%s" % (look, len(seen[look]), "" if look[0] == "R" else "; from star / quasar: " + (text or "none")))
hard = [r for r in table("photons.csv") if r["look"][0] == "X" and int(r["energy_eV"]) > 2000 and math.hypot(*offset(float(r["ra_deg"]), float(r["dec_deg"]), STAR)) < 30]
for r in hard: print("  not counted, above 2 keV: %s, %s eV, %.1f from the star, %.1f from the quasar" % (r["look"], r["energy_eV"], math.hypot(*offset(float(r["ra_deg"]), float(r["dec_deg"]), STAR)), math.hypot(*offset(float(r["ra_deg"]), float(r["dec_deg"]), QUASAR))))

print("\neROSITA's lists")
for name in ("first_list.csv", "second_list.csv"):
    d = sorted(math.hypot(*offset(float(r["ra_deg"]), float(r["dec_deg"]), STAR)) for r in table(name))
    print("  %s: %d sources within one degree, nearest %.0f arcseconds away" % (name, sum(x < 3600 for x in d), d[0]))
ratio = 2.67                                                         # exposure of the second list against the first, from 30 bright sources in both
back = 0.566 * ratio; need = next(n for n in range(60) if at_least(n, back) < math.exp(-6))
limit = next(i / 5000 for i in range(25, 500) if at_least(need, i / 5000 * 165 * ratio * .713 + back) > .95)
print("  listed in 95 of 100 cases from %.3f counts/s on (%.0f s, at least %d photons)" % (limit, 165 * ratio, need))
like = table("like_sources.csv"); first = [float(r["erosita_counts_per_s_within_60_arcsec"]) for r in like]; second = [float(r["erosita_second_list_counts_per_s_within_60_arcsec"]) for r in like]
print("  %d like sources, second list: middle %.2f counts/s = %.1f times 0.033, faintest sixth below %.2f = %.1f times; %d below 0.033" % (len(like), middle(second), middle(second) / .033, middle(second, 1 / 6), middle(second, 1 / 6) / .033, sum(x < .033 for x in second)))

print("\nXMM-Newton's sweeps of 2009 and 2015")
A, B = "XMM 2009-09-14", "XMM 2015-03-16"; n = len(seen[A]) + len(seen[B]); b = BACKGROUND[A] + BACKGROUND[B]
print("  %d photons, background %.2f, chance %.4f; 2015 alone %d photons, background %.2f, chance %.4f" % (n, b, at_least(n, b), len(seen[B]), BACKGROUND[B], at_least(len(seen[B]), BACKGROUND[B])))
print("  a source as bright as the middle like source adds %.1f" % (middle(first) * XMM_PER_EROSITA * (SECONDS[A] + SECONDS[B])))


def bell(x, y, xx, yy, xy):
    "chance per area for two photons in one direction pair (covariance matrix [[xx, xy], [xy, yy]])"
    det = xx * yy - xy * xy
    return math.exp(-(x * x * yy - 2 * x * y * xy + y * y * xx) / 2 / det) / (2 * math.pi * math.sqrt(det))


def one(p, place, shape):
    x, y = offset(*p, place); return sum(w * math.exp(-(x * x + y * y) / 2 / (s * s + SHIFT ** 2)) / (2 * math.pi * (s * s + SHIFT ** 2)) for w, s in shape)


def two(p, q, place, shape):
    (a, c), (d, e) = offset(*p, place), offset(*q, place); v = SHIFT ** 2
    return sum(w * u * bell(a, d, s * s + v, t * t + v, v) * bell(c, e, s * s + v, t * t + v, v) for w, s in shape for u, t in shape)


area = math.pi * 45 ** 2; flat = {k: v * 2.25 / area for k, v in BACKGROUND.items()}; number = {A: max(1 - BACKGROUND[A] * 2.25, .5), B: max(2 - BACKGROUND[B] * 2.25, .5)}


def likelihood(place, shape, use=(0, 1, 2), exactly_one=False):
    "each photon from the source (blurred, one common shift per sweep) or from the flat background"
    a, (c, d) = seen[A][0], seen[B]; na, nb, fa, fb = number[A], number[B], flat[A], flat[B]
    if exactly_one: return fa * nb ** 2 * two(c, d, place, shape) + na * one(a, place, shape) * nb * fb * (one(c, place, shape) + one(d, place, shape))
    r = 1.0
    if 0 in use: r *= na * one(a, place, shape) + fa
    if 1 in use and 2 in use: r *= nb ** 2 * two(c, d, place, shape) + nb * fb * (one(c, place, shape) + one(d, place, shape)) + fb ** 2
    elif 1 in use or 2 in use: r *= nb * one(c if 1 in use else d, place, shape) + fb
    return r


def odds(shape, **k): return likelihood(STAR, shape, **k) / likelihood(QUASAR, shape, **k)


if __name__ == "__main__":
    fixed = [(1, BLUR)]
    print("  star against quasar, as fixed before the look: %.0f to 1" % odds(fixed))
    print("  with the shares of Salvato and others (star 0.395, quasar 0.488) as a start: %.0f to 1" % (odds(fixed) * .394864 / .487521))
    for text, shape in (("blur 7", [(1, 7)]), ("blur 11", [(1, 11)]), ("blur 13", [(1, 13)]), ("8 with a quarter spread over 25", [(.75, 8), (.25, 25)]), ("10 with a quarter spread over 30", [(.75, 10), (.25, 30)])):
        print("    %-34s %.0f to 1" % (text, odds(shape)))
    print("  exactly one of the three is background: %.1f to 1 (blur 11: %.1f)" % (odds(fixed, exactly_one=True), odds([(1, 11)], exactly_one=True)))
    print("  one photon left out: " + ", ".join("%.1f" % odds(fixed, use=u) for u in ((1, 2), (0, 2), (0, 1))) + " to 1")

    print("\nBrightness at %.2f kiloparsecs (erg per second)" % KPC)
    D = 4 * math.pi * (KPC * 3.0857e21) ** 2
    print("  1990: %.1e from ROSAT's flux (0.1 to 2.4 keV), %.1e as a middle like source in eROSITA's first list (0.2 to 2.3 keV); since 2020 below %.1e" % (1.1265e-12 * D, middle(first) / 1.074e12 * D, .033 / 1.074e12 * D))
