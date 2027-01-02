#!/usr/bin/env python3
"""Recompute every number in the entry from the three tables beside this file (numpy only, a few seconds)."""
import collections, csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
read = lambda n: list(csv.DictReader(open(HERE / n)))
num = lambda x: float(x) if x not in ("", None) else np.nan
NEAR, FAR, K = 1 / .3, 2.0, 4.74047        # parallax in mas at 300 and 500 pc


def errors(r):
    k = max(1.0, num(r["ruwe"])) if r["ruwe"] else 1.0
    m = 5 if num(r["g"]) < 6 else 1
    return max(.02 * m, k * num(r["parallax_error"])), max(.03 * m, k * num(r["pmra_error"]), k * num(r["pmdec_error"]))


def axes(r):
    a, d = np.radians(num(r["ra"])), np.radians(num(r["dec"]))
    return np.array([[-np.sin(a), np.cos(a), 0], [-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)],
                     [np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]])


def motion(r, v):                           # km/s between the star's sky velocity and that of the region
    p = num(r["parallax"])
    return np.hypot(*(K * np.array([num(r["pmra"]), num(r["pmdec"])]) / p - (axes(r) @ v)[:2]))


def fit(rows):
    A, b = [], []
    for r in rows:
        p = num(r["parallax"])
        if FAR <= p <= NEAR:
            x = axes(r)
            A += [x[0], x[1]]
            b += [K * num(r["pmra"]) / p, K * num(r["pmdec"]) / p]
            if r["radial_velocity"] and num(r["radial_velocity_error"]) < 5:
                A.append(x[2])
                b.append(num(r["radial_velocity"]))
    A, b = np.array(A), np.array(b)
    keep = np.ones(len(b), bool)
    for _ in range(20):
        v = np.linalg.lstsq(A[keep], b[keep], rcond=None)[0]
        q = b - A @ v
        new = abs(q) < 3 * 1.4826 * np.median(abs(q[keep] - np.median(q[keep])))
        if (new == keep).all():
            break
        keep = new
    return v


def verdict(r):
    if not r["parallax"] or not r["pmra_error"] or r["flag"].lower() == "true" or 3 * errors(r)[0] >= .4:
        return "not testable"
    p, (e, em) = num(r["parallax"]), errors(r)
    if p - 3 * e > NEAR:
        return "nearer"
    if p + 3 * e < FAR:
        return "farther"
    if not FAR <= p <= NEAR:
        return "edge"
    dv, s = motion(r, VEL), K * em / p
    return "in Orion" if dv < LIMIT + 3 * s else "off in motion" if dv > LIMIT + 5 + 3 * s else "motion unclear"


count = lambda rows: dict(collections.Counter(r["verdict"] for r in rows))
outside = lambda rows: sum(r["verdict"] in ("nearer", "farther") for r in rows)
Y, F, S = read("young_stars.csv"), read("field_stars.csv"), read("stars.csv")
train = [r for r in Y if r["half"] == "train" and r["parallax"]]
VEL = fit(train)
raw = np.percentile([motion(r, VEL) for r in train if 3 * errors(r)[0] < .4 and r["flag"].lower() != "true" and FAR <= num(r["parallax"]) <= NEAR], 97.5)
LIMIT = min(10, max(5, raw))
print("space velocity (km/s, equatorial axes)", VEL.round(2), " 97.5 per cent of young stars within %.1f, limit used %.0f km/s" % (raw, LIMIT))
for r in Y + F + S:
    r["verdict"] = verdict(r)
tested = lambda rows: [r for r in rows if r["verdict"] != "not testable"]
x = tested([r for r in Y if r["half"] == "test"])
print("YOUNG STARS", len(x), count(x), "outside %.1f%%, in Orion %.1f%%" % (100 * outside(x) / len(x), 100 * count(x)["in Orion"] / len(x)))
for k in ("north", "west"):
    x = tested([r for r in F if r["field"] == k])
    m = [r for r in x if r["like"] == "member"]
    print("FIELD", k, len(x), count(x), "in Orion %.1f%%" % (100 * count(x)["in Orion"] / len(x)), "| matched to called members:", len(m), "in Orion %.1f%%" % (100 * count(m)["in Orion"] / len(m)))

for r in S:
    r["doubt"] = ""
    if r["g"] and (abs(num(r["g"]) - num(r["v_mag"])) > .6 or not 65 < num(r["ra"]) < 100):
        r["doubt"] = "identity"
    elif r["dr3_parallax"] and r["verdict"] != "not testable":
        e3 = max(.02, num(r["dr3_parallax_error"]) * max(1, num(r["dr3_ruwe"]) if r["dr3_ruwe"] else 1))
        if abs(num(r["parallax"]) - num(r["dr3_parallax"])) > 5 * np.hypot(e3, errors(r)[0]):
            r["doubt"] = "releases"
print("\nLISTED STARS", len(S), dict(collections.Counter(r["label"] for r in S)))
for lab in ("member", "possible", "non-member"):
    a = tested([r for r in S if r["label"] == lab])
    b = [r for r in a if not r["doubt"]]
    c = [r for r in b if r["ruwe"] and num(r["ruwe"]) < 1.4]
    print("%-10s all tested %d, outside %d, %s" % (lab, len(a), outside(a), count(a)))
    print("   set aside:", [(r["star"], r["doubt"], r["verdict"]) for r in a if r["doubt"]])
    print("   kept %d, outside %d (%.1f%%), %s" % (len(b), outside(b), 100 * outside(b) / len(b), count(b)))
    print("   clean fit %d, outside %d (%.1f%%), %s" % (len(c), outside(c), 100 * outside(c) / len(c), count(c)))
U = [r for r in tested(S) if not r["doubt"]]
M = [r for r in U if r["label"] == "member"]
out = sorted((r for r in M if r["verdict"] in ("nearer", "farther")), key=lambda r: -num(r["parallax"]))
hot = [r for r in S if r["label"] == "member" and num(r["log_teff"]) >= 4.25 and r["verdict"] != "not testable"]
print("hot stars (log Teff 4.25 or more), all tested:", len(hot), count(hot))
for n, t in (("an Orion group", lambda k: k not in ("", "field")), ("'field'", lambda k: k == "field"), ("nothing", lambda k: k == "")):
    a = [r for r in M if t(r["kounkel_2018"])]
    print("Kounkel 2018 gives %s: %d listed, %d kept, outside %d" % (n, sum(t(r["kounkel_2018"]) for r in S if r["label"] == "member"), len(a), outside(a)))
for g in "abcd":
    a = [r for r in U if r["subgroup"] == "1" + g]
    print("subgroup 1" + g, {lab: "%d of %d outside" % (outside([r for r in a if r["label"] == lab]), sum(r["label"] == lab for r in a)) for lab in ("member", "possible", "non-member")},
          "| member plus possible: %d of %d outside" % (outside([r for r in a if r["label"] != "non-member"]), sum(r["label"] != "non-member" for r in a)), "listed", sum(r["label"] != "non-member" and r["subgroup"] == "1" + g for r in S))
d3 = collections.Counter()
for r in out:
    if not r["dr3_parallax"]:
        d3["no DR3 parallax"] += 1
        continue
    e3 = 3 * max(.02, num(r["dr3_parallax_error"]) * max(1, num(r["dr3_ruwe"]) if r["dr3_ruwe"] else 1))
    p = num(r["dr3_parallax"])
    d3["same verdict" if (p - e3 > NEAR if r["verdict"] == "nearer" else p + e3 < FAR) else "not decided"] += 1
print("the %d in DR3:" % len(out), dict(d3))
dist = [1000 / num(r["parallax"]) for r in M if r["verdict"] == "in Orion"]
print("called members in Orion: distance, 5th, 50th, 95th percentile", np.percentile(dist, [5, 50, 95]).round(0))
for a, b in ((280, 550), (250, 600)):
    print("nearer than %d pc: %d, farther than %d pc: %d" % (a, sum(1000 / num(r["parallax"]) < a for r in out), b, sum(1000 / num(r["parallax"]) > b for r in out)))
for s in (1.5, 2):
    n = sum(num(r["parallax"]) - 3 * s * errors(r)[0] > NEAR or num(r["parallax"]) + 3 * s * errors(r)[0] < FAR for r in M)
    print("with errors times", s, "outside", n)
def beyond(rows, near, far, k=3, zero=0.0):
    return sum(num(r["parallax"]) + zero - k * errors(r)[0] > 1000 / near or num(r["parallax"]) + zero + k * errors(r)[0] < 1000 / far for r in rows)
print("window 280 to 550 pc: %d, 240 to 610 pc: %d, five errors: %d" % (beyond(M, 280, 550), beyond(M, 240, 610), beyond(M, 300, 500, 5)))
print("parallaxes shifted by -0.05, +0.05, +0.10 mas:", [beyond(M, 300, 500, zero=z) for z in (-.05, .05, .1)], " median DR4 minus DR3: %.3f mas" % np.median([num(r["parallax"]) - num(r["dr3_parallax"]) for r in M if r["dr3_parallax"]]))
for n, h in (("above", [r for r in M if num(r["log_teff"]) >= 4.1]), ("below", [r for r in M if num(r["log_teff"]) < 4.1])):
    print("log Teff %s 4.1: %d of %d outside" % (n, outside(h), len(h)))
T = [r for r in tested([r for r in Y if r["half"] == "test"]) if r["verdict"] in ("nearer", "farther")]
far10 = sum(max(num(r["parallax"]) - NEAR, FAR - num(r["parallax"])) > 10 * errors(r)[0] for r in T)
sky = lambda rows: np.median([[K * num(r[c]) / num(r["parallax"]) for c in ("pmra", "pmdec")] for r in rows], axis=0).round(1)
print("young stars outside %d, by over ten errors %d; the same rate among the members: %.0f" % (len(T), far10, len(T) / 1133 * len(M)))
print("median sky velocity (km/s), near ones and those in Orion:", sky([r for r in T if r["verdict"] == "nearer"]), sky([r for r in Y if r["verdict"] == "in Orion"]))
for g, total, peculiar, magnetic in (("1a", 267, 14, 7), ("1b", 127, 15, 11), ("1c", 276, 24, 13)):      # Semenko 2022, Table 4
    a = [r for r in U if r["subgroup"] == g and r["label"] != "non-member"]
    t = total * (1 - outside(a) / len(a))
    print("%s share peculiar %.3f, magnetic %.3f; total scaled to %.0f: %.3f, %.3f" % (g, peculiar / total, magnetic / total, t, peculiar / t, magnetic / t))
f = [count([r for r in tested(F) if r["field"] == k and r["like"] == "member"]) for k in ("north", "west")]
lost = len(M) - count(M)["in Orion"]
print("chance stars among those in Orion, if all %d others are field: %.0f and %.0f" % (lost, *[lost * c["in Orion"] / (sum(c.values()) - c["in Orion"]) for c in f]))
print("of these with an earlier Gaia answer: %d, none found: %d" % (sum(r["earlier_gaia_answer"] != "none found" for r in out), sum(r["earlier_gaia_answer"] == "none found" for r in out)))
print("\ncalled members outside the window")
for r in out:
    print("  %-11s %-10s %s V %s  1994: %3.0f pc  Gaia: %3.0f pc  (parallax %s, error used %.3f, RUWE %s, earlier: %s)" % (r["star"], r["name"], r["subgroup"], r["v_mag"], 10 ** (num(r["distance_modulus_1994"]) / 5 + 1), 1000 / num(r["parallax"]), r["parallax"], errors(r)[0], r["ruwe"] or "none", r["earlier_gaia_answer"]))
print("non-members in Orion:", [(r["star"], r["name"], round(1000 / num(r["parallax"]))) for r in U if r["label"] == "non-member" and r["verdict"] == "in Orion"])
with open(HERE / "chart.csv", "w", newline="") as h:
    w = csv.writer(h, lineterminator="\n")
    w.writerow(["star", "distance_1994_pc", "distance_gaia_pc", "outcome"])
    for r in M:
        if r["distance_modulus_1994"]:
            w.writerow([r["star"], round(10 ** (num(r["distance_modulus_1994"]) / 5 + 1)), round(1000 / num(r["parallax"])), "outside 300 to 500 pc" if r["verdict"] in ("nearer", "farther") else "inside or unclear"])
