"""Velocities of Griffin & Cornell (2006MNRAS.371.1140G) that stand under another star in online copies of the paper's table 10.
table10.csv: all 628 stars, mean velocity (km/s) and number of measurements in the article and in VizieR J/MNRAS/371/1140.
rows.csv: the stars with another star's value. article_single_measurements are the separate velocities the article prints for the star.
papers.csv: for every paper in both III/249 and SIMBAD, rows that match one to one in velocity and how many lead to the same star,
as they stand and with SIMBAD's stars shuffled inside each paper. Python standard library, offline."""
import csv, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), encoding="utf-8")))
num = lambda s: float(s) if s else None
rows, tab, papers = load("rows.csv"), load("table10.csv"), load("papers.csv")
S = [r for r in rows if r["wrong_in"] == "VizieR and SIMBAD"]
M = [r for r in rows if r["wrong_in"] != "VizieR and SIMBAD"]

read = [t for t in tab if t["article_n"]]
diff = [t for t in read if t["same"] == "0"]
print("table 10: %d stars, %d compared with the article, %d differ" % (len(tab), len(read), len(diff)))
assert {t["star"] for t in diff} == {r["star_listed"] for r in S}
for t in read:
    assert (t["same"] == "1") == ((t["article_n"], num(t["article_velocity"])) == (t["vizier_n"], num(t["vizier_velocity"])))

# the two closed blocks: which row each star's listed value comes from
pos = {t["star"]: i for i, t in enumerate(tab)}
art = {r["star_listed"]: r for r in S}
for a in ("14", "16"):
    B = [r for r in S if r["area"] == a]
    p = sorted(pos[r["star_listed"]] for r in B)
    step = [p.index(pos[r["star_the_value_belongs_to"]]) - p.index(pos[r["star_listed"]]) for r in B]
    print("area %s: %d stars, %s to %s, consecutive rows %s, offsets %s" % (a, len(B), B[0]["star_listed"], B[-1]["star_listed"], p == list(range(p[0], p[0] + len(p))), sorted({s % len(B) for s in step})))
    assert {r["star_the_value_belongs_to"] for r in B} == {r["star_listed"] for r in B}
for r in S:
    o = art[r["star_the_value_belongs_to"]]
    assert (o["article_velocity"], o["article_n"], o["article_flag"]) == (r["vizier_velocity"], r["vizier_n"], r["vizier_flag"])
    assert abs(num(r["simbad_velocity_from_this_paper"]) - num(r["vizier_velocity"])) < .051 and num(r["iii249_velocity"]) == num(r["article_velocity"])
    v = [float(x) for x in r["article_single_measurements"].split()]
    assert len(v) == int(r["article_n"]) and min(v) - .05 <= num(r["article_velocity"]) <= max(v) + .05, r["star_listed"]
print("value, count and binary flag all belong to the other star; SIMBAD equals VizieR; III/249 equals the article: %d of %d" % (len(S), len(S)))

d = [abs(num(r["vizier_velocity"]) - num(r["article_velocity"])) for r in S]
print("off by %.1f to %.1f km/s, median %.1f; 10 or more: %d" % (min(d), max(d), st.median(d), sum(x >= 10 for x in d)))
G = [(num(r["gaia_dr3_velocity"]), num(r["vizier_velocity"]), num(r["article_velocity"])) for r in S if r["gaia_dr3_velocity"]]
far = lambda k, t: sum(abs(g[0] - g[k]) > t for g in G)
print("Gaia DR3 velocity for %d: article within 3 km/s %d, VizieR within 3 km/s %d" % (len(G), len(G) - far(2, 3), len(G) - far(1, 3)))
A = [(num(r["gaia_dr3_velocity"]) if r["gaia_dr3_velocity"] else num(r["gaia_dr2_velocity"]), num(r["vizier_velocity"]), num(r["article_velocity"])) for r in S]
near = sum(abs(g - a) < abs(g - v) for g, v, a in A)
print("Gaia (DR3, or DR2 where DR3 has none) nearer to the article: %d of %d" % (near, len(A)))

print("\nIII/249, one digit of the HD number differs")
for r in M:
    a, b = r["star_listed"][3:], r["star_the_value_belongs_to"][3:]
    assert len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1 and r["star_listed"] not in pos and r["star_the_value_belongs_to"] in pos
    print("  %s for %s: %s km/s, types %s and %s, %s" % (r["star_listed"], r["star_the_value_belongs_to"], r["value_of_that_star"], r["type"], r["type_of_that_star"], r["wrong_in"]))

g5 = [(r["star_listed"], num(r["value_of_that_star"]), num(r["gaia_dr3_velocity"]), num(r["gaia_dr3_error"])) for r in M if r["gaia_dr3_velocity"]]
out = [s for s, v, g, e in g5 if abs(v - g) > 20]
print("Gaia DR3 velocity of the star listed: %d of 5; more than 20 km/s from the listed value: %s" % (len(g5), ", ".join(out)))
assert len(g5) == 4 and len(out) == 3

n, same, sh = (sum(int(p[k]) for p in papers) for k in ("one_to_one_rows", "same_star", "same_star_shuffled"))
print("\npapers %d, one-to-one rows %d, same star %d (%.1f%%), shuffled %.1f%%" % (len(papers), n, same, 100 * same / n, 100 * sh / n))
print("distinct stars with another star's value: %d" % len({r["star_listed"] for r in rows}))
assert len(S) == 31 and len(M) == 5 and near >= 25 and same / n >= .95 and sh / n <= .15
