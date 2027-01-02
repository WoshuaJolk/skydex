"""Temperatures filed under the wrong star in PASTEL (B/pastel, version 2020-01-30) and in SIMBAD's table mesFe_h.
rows.csv: one line per star. star_listed is the star the service names, star_measured the star the paper measured; name_in_paper is the
paper's own name for it. other_teff_* are temperatures from other papers for star_listed in the same service. dr4 columns are Gaia DR4.
median_with is the median once the row is included. The 20 SIMBAD stars are kept apart from the count of 33.
papers.csv: for every paper in both services, rows that match one to one in temperature, gravity and iron, and how many lead to the same star,
as they stand and with SIMBAD's stars shuffled inside each paper. Python standard library, offline."""
import csv, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), encoding="utf-8")))
num = lambda s: float(s) if s else None


def cool(x):  # Mann et al. 2015 with erratum, BP-RP, red dwarfs
    return 3500 * (3.245 - 2.4309 * x + 1.043 * x**2 - 0.2127 * x**3 + 0.01649 * x**4)


def warm(x, m=0.0):  # Mucciarelli et al. 2021, BP-RP, dwarfs
    return 5040 / (0.4929 + 0.5092 * x - 0.0353 * x * x + 0.0192 * m - 0.002 * m * m - 0.0395 * x * m)


rows, papers = load("rows.csv"), load("papers.csv")
P = [r for r in rows if r["catalogue"] == "PASTEL"]
S = [r for r in rows if r["catalogue"] == "SIMBAD"]
print("PASTEL stars %d, SIMBAD stars %d" % (len({r["star_listed"] for r in P}), len({r["star_listed"] for r in S})))
n, same, sh = (sum(int(p[k]) for p in papers) for k in ("single_matches", "same_star", "same_star_shuffled"))
print("papers %d, one-to-one rows %d, same star %d (%.2f%%), shuffled %.1f%%" % (len(papers), n, same, 100 * same / n, 100 * sh / n))

print("\nPASTEL: filed temperature against other papers on the same star")
gap = [float(r["other_teff_median"]) - float(r["teff_K"]) for r in P]
print("  too low by %d to %d K, median %d" % (min(gap), max(gap), st.median(gap)))
drop = [int(r["mean_without"]) - int(r["mean_with"]) for r in P]
few = [d for d, r in zip(drop, P) if int(r["other_teff_rows"]) <= 3]
print("  plain mean falls by %d to %d K; %d stars with at most three other rows: %d to %d K" % (min(drop), max(drop), len(few), min(few), max(few)))
md = sorted((float(r["other_teff_median"]) - float(r["median_with"]), r["other_teff_rows"]) for r in P)
print("  median falls by at most %d K for %d stars; the other four, each with %s other row: %d to %d K" % (md[-5][0], len(md) - 4, "/".join({n for _, n in md[-4:]}), round(md[-4][0] + .01), md[-1][0]))
h = next(r for r in P if r["star_listed"] == "HD 233688")
print("  HD 233688: %s and %s K, mean %s K" % (h["other_teff_median"], h["teff_K"], h["mean_with"]))
ok = both = 0
for r in P:
    a, b, t = num(r["listed_bp_rp"]), num(r["measured_bp_rp"]), float(r["teff_K"])
    if a is None or b is None:
        continue
    both += 1
    ok += a < b and abs(cool(b) / t - 1) <= 0.06 and warm(a, float(r["feh"])) > 1.08 * t
print("  Gaia DR4 colours of both stars: %d; they give the temperature to the companion in %d (25 asked)" % (both, ok))
pl = [(num(r["listed_parallax"]), num(r["measured_parallax"])) for r in P]
pl = [(a, b) for a, b in pl if a and b]
print("  same distance within 2%%: %d of %d" % (sum(abs(a / b - 1) < 0.02 for a, b in pl), len(pl)))

print("\nKept apart, not counted. SIMBAD: SAO numbers of the 1994 paper read as HD numbers")
print("  same number in both names: %d of %d" % (sum(r["paper_or_number_read_as"].split()[1] == r["name_in_paper"].split()[1] for r in S), len(S)))
print("  stars with no temperature from another paper: %d" % sum(r["other_teff_rows"] == "0" for r in S))
a = [warm(float(r["measured_bp_rp"])) / float(r["teff_K"]) - 1 for r in S]
b = [(warm(float(r["listed_bp_rp"])) if float(r["listed_bp_rp"]) < 1.5 else cool(float(r["listed_bp_rp"]))) / float(r["teff_K"]) - 1 for r in S]
print("  colour temperature within 10%%: SAO star %d, HD star %d of %d" % (sum(abs(x) < 0.1 for x in a), sum(abs(x) < 0.1 for x in b), len(S)))
print("  HD star off by %d%% or more in all; typed K or M: %d" % (100 * min(map(abs, b)), sum(r["star_listed_type"][0] in "KM" for r in S)))
assert len(P) == 33 and len(S) == 20 and same / n >= 0.95 and sh / n <= 0.05 and ok >= 25
