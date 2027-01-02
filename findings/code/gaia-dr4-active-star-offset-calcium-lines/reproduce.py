#!/usr/bin/env python3
"""Recomputes the offsets quoted in the entry from stars.csv, catalogue.csv and gagne_table.csv. Needs numpy. Under a minute.
The placebo test is in second.py. The simulations and the second analysis are not in this package.
Errors: bootstrap over sky cells of about 15 degrees (HEALPix level 2, read from the Gaia source_id), so stars of one young group count together."""
import csv, pathlib, numpy as np
D = pathlib.Path(__file__).resolve().parent
def table(n):
    R = list(csv.DictReader(open(D/n, encoding="utf8"))); out = {}
    for k in R[0]:
        v = [r[k] for r in R]
        try: out[k] = np.array([float(x) if x else np.nan for x in v]) if k != "source_id" else np.array([int(x) for x in v])
        except ValueError: out[k] = np.array(v)
    return out
S = table("stars.csv"); K = table("catalogue.csv")
def boot(fun, ids, n=2000):
    rng = np.random.default_rng(20270102); cell = ids >> 55; u = np.unique(cell); where = [np.where(cell == c)[0] for c in u]
    return np.nanstd([fun(np.concatenate([where[j] for j in rng.integers(0, len(u), len(u))])) for _ in range(n)])
med = lambda x: np.median(x) if len(x) else np.nan
def compare(label, col, sel, whole=None):
    """offset of active stars before and after adding the re-measured shift. Inactive stars of the same survey set the zero of the velocities,
    and the inactive stars of sel (or of the larger set "whole", as in the locked run) set the zero of the shift"""
    v = S[col]; u = np.isfinite(v) & (abs(v) < 12) & (S["group"] == "inactive"); fixed = None if whole is None else med(v[whole & u]); m = np.where(sel & np.isfinite(v) & (abs(v) < 12))[0]; v = v[m]; off = (S["rv_gaia"]-S["rv_survey"])[m]; a = S["group"][m] == "active"; s = S["survey"][m]
    def parts(j):
        o, w, q, t = off[j], v[j], a[j], s[j]; z = np.zeros(len(j))
        for x in ("apogee", "galah"):
            k = t == x
            if k.any(): z[k] = med(o[k & ~q])
        b = med((o-z)[q]); y = med(w[~q]) if fixed is None else fixed; return b, med(w[q])-y, med((o-z+w)[q])-y
    al = np.arange(len(m)); r = parts(al); e = [boot(lambda j, i=i: parts(j)[i], S["source_id"][m]) for i in range(3)]
    print(f"{label:<44} active {a.sum():4d} inactive {(~a).sum():4d} | before {r[0]:+.2f} ± {e[0]:.2f} | shift {r[1]:+.2f} ± {e[1]:.2f} | after {r[2]:+.2f} ± {e[2]:.2f}"); return [r[0], e[0], r[1], e[1], r[2], e[2], a.sum()]
C = S["half"] == "confirm"; E = ~C; al = C | E; T = S["teff_survey"]; A, G = S["survey"] == "apogee", S["survey"] == "galah"
print("Offsets in km/s, active minus inactive, Gaia minus the other survey\n\n1. Calcium lines cut (first program)")
compare("first half (explored)", "shift_ca_cut", E); compare("second half (locked test)", "shift_ca_cut", C)
compare("  second half, APOGEE", "shift_ca_cut", C & A, C); compare("  second half, GALAH", "shift_ca_cut", C & G, C)
compare("  GALAH without flagged stars, both halves", "shift_ca_cut", G & (S["survey_flag"] == 0)); U = G & (S["survey_flag"] == 0); compare("  GALAH without flagged stars, second half", "shift_ca_cut", C & U); compare("    of these, below 5000 K", "shift_ca_cut", C & U & (T < 5000)); compare("  only the line cores cut (0.06 nm), second half", "shift_core_cut", C)
compare("  GALAH vsini below 10 km/s, second half", "shift_ca_cut", C & G & (S["vsini_galah"] < 10))
v = S["shift_ca_cut"]; m = C & np.isfinite(v) & (abs(v) < 12); print(f"  rule 1 of the locked test, shift unrounded: {med(v[m & (S['group'] == 'active')])-med(v[m & (S['group'] == 'inactive')]):.4f} (needed 1.0 to 1.5)")
print("\n2. Second program"); compare("second half, calcium cut", "shift2_ca_cut", C); compare("second half, nothing cut", "shift2_full", C)
compare("second half, below 856.5 nm", "shift2_blue", C); compare("second half, above 856.5 nm", "shift2_red", C)
print("\n3. By temperature, both halves"); rows = []
for lo, hi in ((3000, 4000), (4000, 4300), (4300, 4600), (4600, 4800), (4800, 5000), (5000, 5200), (5200, 6000)):
    r = compare(f"{lo}-{hi} K", "shift_ca_cut", (T >= lo) & (T < hi)); m = (T >= lo) & (T < hi) & (S["group"] == "active"); rows.append([round(float(np.median(T[m])))]+[f"{x:.3f}" for x in r[:2]]+[f"{x:.3f}" for x in r[4:6]]+[r[6]])
compare("below 5000 K", "shift_ca_cut", T < 5000); compare("5000 K and above", "shift_ca_cut", T >= 5000); compare("below 5000 K, second half", "shift_ca_cut", C & (T < 5000)); compare("5000 K and above, second half", "shift_ca_cut", C & (T >= 5000))
with open(D/"chart.csv", "w", newline="", encoding="utf8") as f:
    w = csv.writer(f); w.writerow(["temperature_k", "offset_kms", "error_kms", "velocity", "active_stars"])
    for name, i in (("As Gaia published", 1), ("Calcium lines left out", 3)): w.writerows([r[0], r[i], r[i+1], name, r[5]] for r in rows)
print("\n4. Star by star, active: rank correlation of the shift with (survey minus Gaia)")
rank = lambda x: np.argsort(np.argsort(x)).astype(float)
for n, s in (("APOGEE", A), ("GALAH", G)):
    v = S["shift_ca_cut"]; o = S["rv_survey"]-S["rv_gaia"]; m = C & s & (S["group"] == "active") & np.isfinite(v) & (abs(v) < 8) & (abs(o) < 8); w = C & s & (S["group"] == "active") & np.isfinite(v)
    print(f"  {n} {np.corrcoef(rank(v[m]), rank(o[m]))[0, 1]:.2f} ({m.sum()} stars with both under 8 km/s), {np.corrcoef(rank(v[w]), rank(o[w]))[0, 1]:.2f} with all {w.sum()}; Gaia and the survey differ by over 8 km/s for {(C & s & (S['group'] == 'active') & (abs(o) > 8)).sum()} active and {(C & s & (S['group'] == 'inactive') & (abs(o) > 8)).sum()} inactive stars")
print("\n5. Same template temperature (4250-5250 K), catalogue velocities only, both halves")
B = {int(r["teff_k"]): float(r["rv_bias_kms"]) for r in csv.DictReader(open(D/"gagne_table.csv")) if r["fallback"] == "False"}
off = K["rv_gaia"]-K["rv_survey"]; tt = K["teff_template"]; ok = np.isfinite(off) & (tt >= 4250) & (tt <= 5250); act = K["group"] == "active"; b = np.array([B.get(int(t), np.nan) if np.isfinite(t) else np.nan for t in tt])
for s in ("apogee", "galah"):
    for n, m in (("inactive", ok & ~act), ("active", ok & act)):
        m = m & (K["survey"] == s) & np.isfinite(b); o = off[m]; c = (off-b)[m]; i = K["source_id"][m]
        print(f"  {s:<7}{n:<9} n={m.sum():4d} Gaia minus survey {np.median(o):+.2f} ± {boot(lambda j: med(o[j]), i):.2f} | after subtracting the table {np.median(c):+.2f} ± {boot(lambda j: med(c[j]), i):.2f}")
print("\n6. Stars chosen by GALAH H-alpha (lowest 1%) instead of Gaia's calcium index, against matched ordinary stars")
H = table("halpha_stars.csv"); a = H["low_halpha"] == 1; ok = np.isfinite(H["shift_ca_cut"]) & (abs(H["shift_ca_cut"]) < 12); o = H["gaia_minus_galah"]-med(H["gaia_minus_galah"][~a]); v = H["shift_ca_cut"]-med(H["shift_ca_cut"][~a & ok])
for n, m in (("all", a & ok), ("Gaia index 0.05 and above", a & ok & (H["gaia_activityindex"] >= .05)), ("Gaia index below 0.05", a & ok & ~(H["gaia_activityindex"] >= .05)), ("below 5000 K", a & ok & (H["teff_galah"] < 5000))):
    i = H["source_id"][m]; x, y = o[m], v[m]; k = (abs(x) < 8) & (abs(y) < 8)
    print(f"  {n:<26} n={m.sum():3d} before {med(x):+.2f} ± {boot(lambda j: med(x[j]), i):.2f} | shift {med(y):+.2f} ± {boot(lambda j: med(y[j]), i):.2f} | after {med(x+y):+.2f} ± {boot(lambda j: med((x+y)[j]), i):.2f} | rank correlation {np.corrcoef(rank(y[k]), rank(-x[k]))[0, 1]:.2f}")
L = set(S["source_id"][C]); new = np.array([x not in L for x in H["source_id"]]); m = a & ok & new; i = H["source_id"][m]
print(f"  not in the locked test     n={m.sum():3d} before {med(o[m]):+.2f} ± {boot(lambda j: med(o[m][j]), i):.2f} | shift {med(v[m]):+.2f} ± {boot(lambda j: med(v[m][j]), i):.2f} | after {med((o+v)[m]):+.2f} ± {boot(lambda j: med((o+v)[m][j]), i):.2f}")
print(f"  at 5000 K or hotter: {(H['teff_galah'][a & ok] >= 5000).sum()} of {(a & ok).sum()}; comparison stars with a Gaia index: {np.isfinite(H['gaia_activityindex'][~a]).sum()}")
d = abs(S["rv_gaia"]-S["rv_survey"]) > 8; q = C & G & (S["group"] == "active"); print("\n7. Active GALAH stars of the second half that differ from Gaia by over 8 km/s, and the rest")
for n, m in (("over 8", q & d), ("under 8", q & ~d)): print(f"  {n:<8} n={m.sum()} flagged by GALAH {np.mean(S['survey_flag'][m] != 0):.0%}, fitted rotation above 20 km/s {np.mean(S['vsini_fit'][m] > 20):.0%}")
