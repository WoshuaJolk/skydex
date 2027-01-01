"""Recomputes every number in the entry from the attached tables. Python standard library only, a few seconds.
scan_table.py makes flagged.csv, unaffected_with_z.csv, counts.csv, releases.csv and chart.csv from the public NED-D files."""
import csv, math, random, statistics
from pathlib import Path
H = Path(__file__).parent
read = lambda n: list(csv.DictReader(open(H / n, encoding="utf8")))
bad = []


def say(text, got, want, tol=0):
    ok = abs(got - want) <= tol
    print(("ok   " if ok else "WRONG"), text, round(got, 4), "" if ok else f"(text says {want})")
    if not ok:
        bad.append(text)


def res(mu, D, z):                       # 5 log10(D (1+z)) + 25 - (m-M): zero when D = D_L/(1+z)
    return 5 * math.log10(D * (1 + z)) + 25 - mu


lz = lambda z: 5 * math.log10(1 + z)
F = read("flagged.csv")
for r in F:
    r["x"] = res(float(r["m_M"]), float(r["D_Mpc"]), float(r["z"] or 0))
    r["zz"] = float(r["z"] or 0)
C = {k: [r for r in F if r["class"] == k] for k in ("divided_twice", "not_divided", "h0_factor", "other")}
N = {r["name"]: int(r["value"]) for r in read("counts.csv")}
say("rows in the file", N["rows"], 272573)
say("rows flagged", len(F), 130)
say("per cent of rows not flagged", 100 * (1 - len(F) / N["rows"]), 99.95, 0.005)
three = C["divided_twice"] + C["not_divided"] + C["h0_factor"]
two = C["divided_twice"] + C["not_divided"]
say("rows claimed", len(two), 65)
say("papers they come from", len({r["refcode"] for r in two}), 8)
say("divided twice", len(C["divided_twice"]), 51)
say("galaxies among them", len({r["galaxy"] for r in C["divided_twice"]}), 45)
say("papers among them", len({r["refcode"] for r in C["divided_twice"]}), 6)
say("not divided", len(C["not_divided"]), 14)
say("H0/100 rows, not claimed", len(C["h0_factor"]), 23)
say("other flags, not claimed", len(C["other"]), 42)
for ref, n in (("2015MNRAS.451.3001T", 25), ("1998ApJ...493L..53G", 8), ("2007ApJ...659..122J", 7), ("2013ApJ...773...53F", 6), ("2009ApJ...694.1067P", 3), ("1998ApJ...507...46S", 2)):
    say("divided twice, " + ref, sum(r["refcode"] == ref for r in C["divided_twice"]), n)
say("not divided, 2017MNRAS.472.4233D", sum(r["refcode"] == "2017MNRAS.472.4233D" for r in C["not_divided"]), 13)
say("H0 factor, 2006astro.ph..9262M", sum(r["refcode"] == "2006astro.ph..9262M" for r in C["h0_factor"]), 17)
say("H0 factor, 2005MNRAS.356.1117S", sum(r["refcode"] == "2005MNRAS.356.1117S" for r in C["h0_factor"]), 6)
say("smallest redshift, divided twice", min(r["zz"] for r in C["divided_twice"]), 0.04, 0.001)
say("largest redshift, divided twice", max(r["zz"] for r in C["divided_twice"]), 2.315, 0.001)
say("largest factor by which D is low", max(1 + r["zz"] for r in C["divided_twice"]), 3.3, 0.02)
say("mean D ratio, divided twice, Terlevich rows", statistics.median(10 ** (r["x"] / 5) for r in C["divided_twice"] if r["refcode"] == "2015MNRAS.451.3001T"), 0.32, 0.03)

# main evidence: the two formula groups against rows that are not flagged
U = read("unaffected_with_z.csv")
u = sorted(abs(res(float(r["m_M"]), float(r["D_Mpc"]), float(r["z"]))) for r in U)
say("unaffected rows with a redshift", len(u), 15833)
say("99th percentile of their residual (mag)", u[int(0.99 * len(u))], 0.042, 0.001)
say("per cent of them within 0.022 mag of the definition", 100 * sum(a <= 0.022 for a in u) / len(u), 98.3, 0.05)
d1 = [abs(r["x"] + lz(r["zz"])) for r in C["divided_twice"]]
d2 = [abs(r["x"] - lz(r["zz"])) for r in C["not_divided"]]
say("largest residual, divided-twice rows after one more (1+z) (mag)", max(d1), 0.011, 0.001)
say("largest residual, not-divided rows after (1+z) (mag)", max(d2), 0.020, 0.001)
say("3 per cent in distance (mag)", 5 * math.log10(1.03), 0.064, 0.001)
rng = random.Random(20270101)
zs = [float(r["z"]) for r in U]
hits = sum(abs(r["x"] + lz(rng.choice(zs))) < 0.04 or abs(r["x"] - lz(rng.choice(zs))) < 0.04 for _ in range(1000) for r in C["divided_twice"] + C["not_divided"]) / 1000
say("of the 65, mean number matching with another row's redshift", hits, 2.6, 0.1)

# the control written before the run: take D from the next row and require most rows to be flagged
def flagged(i, j):
    return abs(res(float(U[i]["m_M"]), float(U[j]["D_Mpc"]), float(U[i]["z"]))) > max(5 * math.log10(1.03), float(U[i]["err"] or 0))


say("first control, per cent flagged with D from the next row", 100 * sum(flagged(i, i + 1) for i in range(len(U) - 1)) / (len(U) - 1), 50, 0.5)
say("second control, per cent flagged with D from a random row", 100 * sum(flagged(i, rng.randrange(len(U))) for i in range(len(U))) / len(U), 94, 0.5)

# which column is wrong
P = [r for r in read("paper_moduli.csv") if r["class"] != "h0_factor"]
say("rows listed", len(P), 65)
say("m-M found in the source paper", sum(r["status"] == "found in the paper" for r in P), 33)
say("m-M not tabulated (Terlevich et al.)", sum(r["status"] == "not tabulated in the paper" for r in P), 25)
say("m-M not found in the arXiv text", sum(r["status"] == "not found in the arXiv text" for r in P), 7)
say("of these, Folatelli et al.", sum(r["status"] == "not found in the arXiv text" and r["refcode"] == "2013ApJ...773...53F" for r in P), 6)


def dl(z, h0, om=0.3, n=400):            # luminosity distance in Mpc, flat universe
    s = sum(((om * (1 + (i + 0.5) * z / n) ** 3 + 1 - om) ** -0.5) for i in range(n)) * z / n
    return (1 + z) * 299792.458 / h0 * s


T = [r for r in C["divided_twice"] if r["refcode"] == "2015MNRAS.451.3001T"]
off = [float(r["m_M"]) - (5 * math.log10(dl(r["zz"], float(r["H0"]))) + 25) for r in T]
say("Terlevich rows, median of m-M minus the model luminosity modulus (mag)", statistics.median(off), 0, 0.1)
off2 = [5 * math.log10(float(r["D_Mpc"]) * (1 + r["zz"]) / dl(r["zz"], float(r["H0"]))) for r in T]
say("Terlevich rows, median of D against the model (mag)", statistics.median(off2), -2.5, 0.15)
Q = {r["refcode"]: (int(r["rows_with_z_in_file"]), int(r["rows_divided_twice_or_not_divided"])) for r in read("paper_totals.csv")}
for ref, total, n in (("2007ApJ...659..122J", 0, 7), ("2013ApJ...773...53F", 0, 6), ("2017MNRAS.472.4233D", 0, 13), ("2009ApJ...694.1067P", 0, 3)):
    say(ref + " rows flagged of " + str(Q[ref][0]) + " with a redshift", Q[ref][1], n)

# the 25 Terlevich et al. rows: modulus in the file, against a model curve and against the paper's own table
X = read("terlevich.csv")
model = lambda r, k: 5 * math.log10(dl(float(r[k]), 74.3)) + 25
say("Terlevich rows", len(X), 25)
say("largest distance of the file's modulus from the redshift curve (mag)", max(abs(float(r["file_m_M"]) - model(r, "file_z")) for r in X), 0.011, 0.0006)
own = [2.5 * (5.05 * float(r["log_sigma"]) + 33.11) - 2.5 * math.log10(float(r["flux_1e-17"]) * 1e-17) - 100.2 - model(r, "paper_z") for r in X]
say("scatter of the moduli from the paper's own equations about the curve (mag)", statistics.pstdev(own), 0.91, 0.005)
say("largest distance of those moduli from the curve (mag)", max(map(abs, own)), 1.85, 0.02)
say("largest difference of D from the model angular diameter distance (per cent)", max(abs(float(r["file_D_Mpc"]) / (dl(float(r["file_z"]), 74.3) / (1 + float(r["file_z"])) ** 2) - 1) * 100 for r in X), 0.5, 0.06)
Y = read("sources_z01.csv")
say("sources with five or more rows above z = 0.1", len(Y), 46)
say("sources that follow a redshift curve with a median deviation below 0.02 mag", sum(float(r["median_deviation_mag"]) < 0.02 for r in Y), 1)
say("the next closest source (mag)", sorted(float(r["median_deviation_mag"]) for r in Y)[1], 0.025, 0.0006)

# releases
R = read("releases.csv")
say("releases read", len(R), 21)
say("releases with both kinds", sum(int(r["divided_twice"]) > 0 and int(r["not_divided"]) > 0 for r in R), 21)
say("first release with 14 not divided is 15.1.0 of 2018", "D-15.1.0" in next(r["file"] for r in R if int(r["not_divided"]) == 14), True)
say("divided-twice rows in release 2.5.1", int(R[0]["divided_twice"]), 6)
first = next(r["file"] for r in R if int(r["divided_twice"]) == 51)
say("first release with 51 is 11.1.0 of 2016", "D-11.1.0-20160208" in first, True)
Ch = read("chart.csv")
say("chart points", len(Ch), 265)
print("FAILED: " + "; ".join(bad) if bad else "All numbers agree.")
raise SystemExit(bool(bad))
