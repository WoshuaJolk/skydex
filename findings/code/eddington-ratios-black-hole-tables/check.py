"""Eddington ratios recomputed from each table's own luminosity and mass. Standard library only, runs offline."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(H, "tables.csv"), encoding="utf8")))
for r in R:
    for k in ("log_lbol", "log_mass", "printed_ratio", "eddington_constant"): r[k] = float(r[k])
    r["ratio"] = 10 ** (r["log_lbol"] - r["log_mass"]) / r["eddington_constant"]
    r["off"] = math.log10(r["printed_ratio"] / r["ratio"])
    r["bad"] = abs(r["off"]) > 0.08
for p in ("XQR-30", "X-shooter/ALMA", "JADES"):
    s = [r for r in R if r["paper"] == p]; b = [r for r in s if r["bad"]]
    print(p, len(s), "ratios tested,", len(b), "off by more than 0.08 dex; largest offset of the others %.3f dex" % max(abs(r["off"]) for r in s if not r["bad"]))
    for r in b: print("   row %2s %-16s %-15s printed %.2f  recomputed %.3f  x%.2f" % (r["row"], r["object"], r["column"], r["printed_ratio"], r["ratio"], 10 ** r["off"]))
# 1. XQR-30: the printed values of rows 31 to 42 are those of rows 1 to 12 (order: 12, 2 to 10, 1, 11)
X = {(int(r["row"]), r["column"]): r for r in R if r["paper"] == "XQR-30"}
src = [12, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 11]
C4, M2 = "C IV (Coatman)", "Mg II"
val = sum(X[31 + k, c]["printed_ratio"] == X[s, c]["printed_ratio"] for k, s in enumerate(src) for c in (C4, M2))
err = [sum(X[31 + k, c]["printed_error"] == X[s, c]["printed_error"] for k, s in enumerate(src)) for c in (C4, M2)]
print("XQR-30, rows 31 to 42: values equal to the source row", val, "of 24; errors equal: C IV", err[0], "of 12, Mg II", err[1], "of 12")
assert val == 24 and err == [12, 0]
assert not [r for r in R if r["paper"] == "XQR-30" and r["bad"] and int(r["row"]) <= 30]
good = [r for r in R if not r["bad"] and not (r["paper"] == "XQR-30" and int(r["row"]) > 30)]
print("ratios outside the 33 cells:", len(good), "largest offset %.3f dex" % max(abs(r["off"]) for r in good))
# 2. The masses themselves, from line width and continuum
ok = n = 0; worst = 0
for r in R:
    if not r["fwhm_km_s"] or not r["log_continuum"]: continue
    w, l = float(r["fwhm_km_s"]) / 1000, float(r["log_continuum"]) - 44
    if r["column"] in ("Mg II", "Mg II (VO09)"): m = 6.86 + 0.5 * l + 2 * math.log10(w)
    elif r["column"] == "Mg II (Shen)": m = 6.74 + 0.62 * l + 2 * math.log10(w)
    elif r["column"] == "C IV (VP06)": m = 6.66 + 0.53 * l + 2 * math.log10(w)
    else: continue
    n += 1; d = abs(m - r["log_mass"]); ok += d < 0.05
    if d >= 0.05: print("   mass off:", r["paper"], r["object"], r["column"], "%.2f printed, %.2f" % (r["log_mass"], m))
print("masses reproduced within 0.05 dex:", ok, "of", n)
# 3. GN-11836: mass from the printed ratio, and from the line width of Maiolino et al. (1451 km/s)
g = next(r for r in R if r["object"] == "GN-11836")
a = g["log_lbol"] - math.log10(1.26e38 * g["printed_ratio"])
b = 6.60 + 0.47 * (g["log_lbol"] - math.log10(130) - 42) + 2.06 * math.log10(1.451)
w = 1000 * 10 ** ((g["log_mass"] - 6.60 - 0.47 * (g["log_lbol"] - math.log10(130) - 42)) / 2.06)
print("GN-11836 log mass: printed %.2f, from its ratio %.2f, from a width of 1451 km/s %.2f; width needed for 6.06: %.0f km/s" % (g["log_mass"], a, b, w))
# 4. Effect on the median of the X-shooter/ALMA sample (Shen Mg II mass, else C IV VP06)
F = {}
for r in R:
    if r["paper"] == "X-shooter/ALMA": F.setdefault(r["object"], {})[r["column"]] = r
def med(k):
    v = sorted((d.get("Mg II (Shen)") or d["C IV (VP06)"])[k] for d in F.values() if "Mg II (Shen)" in d or "C IV (VP06)" in d)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2, len(v)
print("adopted ratios, median: printed %.2f (N = %d), recomputed %.2f" % (*med("printed_ratio"), med("ratio")[0]))
# 5. Points read from the vector figures in the arXiv source files
for f in csv.DictReader(open(os.path.join(H, "figures.csv"), encoding="utf8")):
    if f["figure"].startswith("XQR"):
        r = next(r for r in R if r["object"] == f["object"] and r["column"] == M2)
        print("figure: %-14s plotted %.3f, recomputed %.3f, printed %.2f" % (f["object"], float(f["axis_2"]), r["ratio"], r["printed_ratio"]))
        assert abs(float(f["axis_2"]) / r["ratio"] - 1) < 0.03
    else: print("figure: GN-11836 plotted at log mass %s, log luminosity %s" % (f["axis_1"], f["axis_2"]))
# 6. The chart
C = list(csv.DictReader(open(os.path.join(H, "chart.csv"), encoding="utf8")))
want = [(("%.3f" % r["ratio"]), ("%g" % r["printed_ratio"]), ("Agrees" if not r["bad"] else r["paper"])) for r in R]
assert [(c["recomputed"], c["printed"], c["group"]) for c in C] == want
print("PASS")
