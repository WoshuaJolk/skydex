"""04_extra.py — supplementary tables for the 1062 persistence measurement
(copied mechanics from code/muse_persistence/04_extra.py, adapted strata).
Writes summary_extra.txt.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np, pandas as pd
ROOT = os.environ.get("SKY_ROOT", "."); W = ROOT + "/work/muse_edfpersistence/"
T = pd.read_csv(W + "targets.csv"); M = pd.read_csv(W + "measurements.csv")
A = M[M.kind == "target"].merge(T, left_on="target_row", right_index=True, suffixes=("", "_t"), how="left")
A["ratio"] = A.flux02 / A.kron
lag1c = A[(A.lag == 1) & (A["shift"] == "centre")][["target_row", "flux02"]].rename(columns={"flux02": "f1"})
A = A.merge(lag1c, on="target_row", how="left")
A["interv_bad"] = (A.lag >= 2) & (A.f1 > 0.005 * A.kron)
m = (A.ndq == 0) & np.isfinite(A.flux02) & (A.edge == 0) & ~A.contam1.fillna(False).astype(bool)
if "contam2" in A: m &= ~A.contam2.fillna(False).astype(bool)
if "interv_cat" in A: m &= ~A.interv_cat.fillna(False).astype(bool)
if "contamF" in A: m &= ~A.contamF.fillna(False).astype(bool)
m &= ~A.interv_bad.fillna(False).astype(bool)
C = A[m].copy()
out = open(W + "summary_extra.txt", "w")
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")
def line(lab, g):
    if len(g) == 0: return
    P("%-52s n=%-5d medkron=%.3e medAB=%.2f medFlux=%.1f medRatio=%.4e wmeanFlux=%.1f" % (
        lab, len(g), np.median(g.kron), np.median(g.ab), np.median(g.flux02), np.median(g.ratio),
        np.average(g.flux02, weights=1 / np.maximum(g.err02, 1e-9)**2)))
cen = C[C["shift"] == "centre"]
P("=== lag1 flux (not ratio) by AB bin x sat, centre vs shifted ===")
for b in ["-99-15", "15-16", "16-17", "17-18", "18-19", "19-20", "20-21"]:
    for sv in (True, False):
        g = cen[(cen.lag == 1) & (cen.ab_bin == b) & (cen.sat == sv)]
        if len(g) >= 10: line("centre lag1 %s sat=%s" % (b, sv), g)
    for sh in ("shiftA", "shiftB"):
        g = C[(C.lag == 1) & (C["shift"] == sh) & (C.ab_bin == b)]
        if len(g) >= 10: line("%s lag1 %s all" % (sh, b), g)
P("=== lag2/farlag centre flux by bin (sat) ===")
for lag in (2, 3):
    for b in ["-99-15", "15-16", "16-17", "17-18", "18-19"]:
        g = cen[(cen.lag == lag) & (cen.ab_bin == b) & (cen.sat == True)]
        if len(g) >= 10: line("centre lag%d %s sat" % (lag, b), g)
P("=== per filter, saturated AB<=19 and AB16-18 ===")
for filt, g0 in cen.groupby("filt"):
    for lag in (1, 2):
        g = g0[(g0.lag == lag) & (g0.sat == True) & (g0.ab <= 19)]
        if len(g) >= 20: line("%s lag%d satAB<=19" % (filt, lag), g)
        g = g0[(g0.lag == lag) & (g0.sat == True) & (g0.ab >= 16) & (g0.ab < 18)]
        if len(g) >= 20: line("%s lag%d satAB16-18" % (filt, lag), g)
P("=== per detector lag1 sat AB16-18 ===")
for det, g0 in cen.groupby("det"):
    g = g0[(g0.lag == 1) & (g0.sat == True) & (g0.ab >= 16) & (g0.ab < 18)]
    if len(g) >= 10: line("det%02d lag1 sat16-18" % det, g)
P("=== paired lag2/lag1 and farlag/lag1 fluxes ===")
piv = cen.pivot_table(index="target_row", columns="lag", values="flux02", aggfunc="first")
for lab, sel in [("sat AB<=19", (T.sat == True) & (T.ab <= 19)), ("sat AB16-18", (T.sat == True) & (T.ab >= 16) & (T.ab < 18)),
                 ("all AB<=19", T.ab <= 19), ("unsat AB17-19", (T.sat != True) & (T.ab >= 17) & (T.ab < 19))]:
    ids = T.index[sel]; d = piv.loc[piv.index.intersection(ids)].dropna(subset=[1, 2])
    d1 = d[d[1] > 30]
    if len(d):
        P("%s paired n=%d medianF1=%.1f medianF2=%.1f ratio_of_medians=%.3f median_paired_ratio(F1>30,n=%d)=%.3f" % (
            lab, len(d), d[1].median(), d[2].median(), d[2].median() / d[1].median() if d[1].median() != 0 else np.nan,
            len(d1), float(np.median(d1[2] / d1[1])) if len(d1) else np.nan))
    d3 = d.dropna(subset=[3]) if 3 in d else d
    if len(d3) and 3 in d3:
        P("%s lag3/lag1 ratio_of_medians=%.4f (n=%d)" % (lab, d3[3].median() / d3[1].median(), len(d3)))
P("=== same-sky paired flux differences (1062-specific sky-free decay estimator) ===")
for lab, sel in [("sat AB<=19", (T.sat == True) & (T.ab <= 19)), ("sat AB16-18", (T.sat == True) & (T.ab >= 16) & (T.ab < 18))]:
    ids = T.index[sel]; d = piv.loc[piv.index.intersection(ids)].dropna(subset=[1, 2])
    if len(d):
        P("%s n=%d median(F2-F1)=%.2f nJy ; median F1=%.2f ; median(F2-F1)/medianF1=%.3f" % (
            lab, len(d), float((d[2] - d[1]).median()), float(d[1].median()),
            float((d[2] - d[1]).median() / d[1].median()) if d[1].median() != 0 else np.nan))
P("=== alternative denominators (lag1 sat <=19) ===")
g = cen[(cen.lag == 1) & (cen.sat == True) & (cen.ab <= 19)]
for col in ("kron", "psf_flux", "pred_aper04"):
    P("%s median F_lat/%s = %.4e" % (col, col, float(np.median(g.flux02 / g[col]))))
P("=== kron/psf ratio by AB bin (saturated denominator sanity) ===")
for b, g0 in cen[cen.lag == 1].groupby("ab_bin"):
    P("%s median kron/psf=%.3f median kron/aper04=%.3f n=%d" % (
        b, float(np.median(g0.kron / g0.psf_flux)), float(np.median(g0.kron / g0.pred_aper04)), len(g0)))
P("=== real vs control detection fractions (lag1, AB<=19) ===")
for sh in ("centre", "shiftA", "shiftB"):
    g = C[(C.lag == 1) & (C["shift"] == sh) & (C.ab <= 19)]
    P("%s: fraction flux>3sigma = %.4f (n=%d)" % (sh, float((g.flux02 > 3 * g.err02).mean()), len(g)))
out.close()
