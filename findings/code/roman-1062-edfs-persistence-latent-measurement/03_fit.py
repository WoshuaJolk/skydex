"""03_fit.py — frozen fits + gate evaluation for the 1062 persistence measurement.
Mechanics copied from code/muse_persistence/03_fit.py; strata per
work/muse_edfpersistence/RULES.md (frozen 2026-12-14). Writes summary.txt, fit_bins.csv,
gates.txt and the headline numbers.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np, pandas as pd
ROOT = os.environ.get("SKY_ROOT", "."); W = ROOT + "/work/muse_edfpersistence/"
T = pd.read_csv(W + "targets.csv"); PR = pd.read_csv(W + "pairs.csv")
M = pd.read_csv(W + "measurements.csv"); C = pd.read_csv(W + "controls_targets.csv")
out = open(W + "summary.txt", "w")
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")

def wstat(df):
    d = df[np.isfinite(df.ratio) & np.isfinite(df.ratio_err) & (df.ratio_err > 0)]
    if len(d) == 0: return (np.nan,)*7
    w = 1 / d.ratio_err.to_numpy()**2; x = d.ratio.to_numpy()
    wm = np.sum(w * x) / np.sum(w); we = np.sqrt(1 / np.sum(w))
    rng = np.random.default_rng(20261214); boots = []
    for _ in range(200):
        idx = rng.integers(0, len(x), len(x)); boots.append(np.sum(w[idx] * x[idx]) / np.sum(w[idx]))
    be = np.std(boots)
    return wm, we, be, float(np.median(x)), *np.percentile(x, [16, 84]), len(d)

rows = []
def fmtrow(lab, df):
    wm, we, be, med, p16, p84, n = wstat(df)
    nn = int(n) if n == n else 0
    P("%-52s n=%-6d wmean=%.4e +- %.2e (boot %.2e) median=%.4e [%.2e, %.2e]" % (lab, nn, wm, we, be, med, p16, p84))
    rows.append(dict(label=lab, n=nn, wmean=wm, werr=we, boot=be, median=med, p16=p16, p84=p84))
    return wm, max(we, be)

# merge and clean per frozen cuts
M1 = M[M.kind == "target"].merge(T, left_on="target_row", right_index=True, suffixes=("", "_t"), how="left")
A = M1.copy()
A["ratio"] = A.flux02 / A.kron; A["ratio_err"] = A.err02 / A.kron
A["ratio04"] = A.flux04 / A.kron; A["ratio04_err"] = A.err04 / A.kron
lag1c = A[(A.lag == 1) & (A["shift"] == "centre")][["target_row", "flux02"]].rename(columns={"flux02": "f1"})
A = A.merge(lag1c, on="target_row", how="left")
A["interv_bad"] = (A.lag >= 2) & (A.f1 > 0.005 * A.kron)
def clean_mask(a):
    m = (a.ndq == 0) & np.isfinite(a.flux02) & (a.edge == 0)
    m &= ~a.contam1.fillna(False).astype(bool)
    if "contam2" in a: m &= ~a.contam2.fillna(False).astype(bool)
    if "interv_cat" in a: m &= ~a.interv_cat.fillna(False).astype(bool)
    if "contamF" in a: m &= ~a.contamF.fillna(False).astype(bool)
    m &= ~a.interv_bad.fillna(False).astype(bool)
    return m
A["clean"] = clean_mask(A)
cen = A[(A["shift"] == "centre") & A.clean].copy()
P("measurements rows %d ; target centre rows clean %d of %d" % (len(M), len(cen), int(((A["shift"] == "centre")).sum())))
P("pairs %d (dates %s) ; targets %d ; detectors %d" % (len(PR), sorted(PR.date.unique()), len(T), T.det.nunique()))
P("targets measured (centre, clean) by pred AB bin:")
P(cen.groupby(["ab_bin", "lag"]).size().to_string())

# pooled strata
for lag in (1, 2, 3):
    fmtrow("ALL centre lag=%d AB<=19" % lag, cen[(cen.lag == lag) & (cen.ab <= 19)])
    fmtrow("SAT centre lag=%d AB<=19" % lag, cen[(cen.lag == lag) & (cen.ab <= 19) & (cen.sat == True)])
    fmtrow("UNSAT centre lag=%d AB<=19" % lag, cen[(cen.lag == lag) & (cen.ab <= 19) & (cen.sat != True)])
for b in ["-99-15", "15-16", "16-17", "17-18", "18-19", "19-20", "20-21"]:
    for lag in (1, 2, 3):
        fmtrow("ABbin %s lag=%d" % (b, lag), cen[(cen.lag == lag) & (cen.ab_bin == b)])
# per filter
for filt, g in cen[cen.lag == 1].groupby("filt"):
    fmtrow("lag1 %s sat AB<=19" % filt, g[(g.sat == True) & (g.ab <= 19)])
for filt, g in cen[cen.lag == 2].groupby("filt"):
    fmtrow("lag2 %s sat AB<=19" % filt, g[(g.sat == True) & (g.ab <= 19)])
# per detector
for det, g in cen[(cen.lag == 1) & (cen.ab <= 19)].groupby("det"):
    if len(g) >= 30: fmtrow("lag1 det%02d AB<=19" % det, g)
pool = cen[(cen.lag == 1) & (cen.ab <= 19)]
wm_pool, we_pool, be_pool, med_pool, p16, p84, n_pool = wstat(pool)
chi2 = 0.0; dof = 0
for det, g in pool.groupby("det"):
    if len(g) >= 30:
        a, b2, c, _, _, _, _ = wstat(g); chi2 += ((a - wm_pool) / b2)**2; dof += 1
P("DETECTOR chi2 vs pooled lag1: chi2=%.1f dof=%d (pooled %.4e)" % (chi2, max(dof - 1, 0), wm_pool))
# shifted controls
for sh in ("shiftA", "shiftB"):
    s = A[(A["shift"] == sh) & A.clean]
    for lag in (1, 2, 3):
        fmtrow("%s lag=%d AB<=19" % (sh, lag), s[(s.lag == lag) & (s.ab <= 19)])
res = pd.DataFrame(rows); res.to_csv(W + "fit_bins.csv", index=False)
def get(lab):
    r = res[res.label == lab]
    return (float(r.wmean.iloc[0]), float(r.werr.iloc[0]), float(r.boot.iloc[0]), int(r.n.iloc[0])) if len(r) else (np.nan,)*4

# decay ratios (pooled)
P("")
for base in ["SAT centre lag=1 AB<=19", "ALL centre lag=1 AB<=19"]:
    w1, e1, b1, n1 = get(base)
    for L in (2, 3):
        w2, e2, b2, n2 = get(base.replace("lag=1", "lag=%d" % L))
        if np.isfinite(w1) and w1 != 0:
            P("DECAY %s lag%d/lag1 = %.4f +- %.4f" % (base, L, w2 / w1, abs(w2 / w1) * np.hypot(max(e2, b2) / w2, max(e1, b1) / w1) if w2 != 0 else np.nan))
# paired decay (copied)
piv = cen.pivot_table(index="target_row", columns="lag", values="flux02", aggfunc="first")
for lab, sel in [("sat AB<=19", (T.sat == True) & (T.ab <= 19)), ("sat AB16-18", (T.sat == True) & (T.ab >= 16) & (T.ab < 18)),
                 ("all AB<=19", T.ab <= 19), ("unsat AB17-19", (T.sat != True) & (T.ab >= 17) & (T.ab < 19))]:
    ids = T.index[sel]; d = piv.loc[piv.index.intersection(ids)].dropna(subset=[1, 2])
    d1 = d[d[1] > 30]
    if len(d):
        P("PAIRED %s n=%d medianF1=%.1f medianF2=%.1f ratio_of_medians=%.3f median_paired_ratio(F1>30,n=%d)=%.3f" % (
            lab, len(d), d[1].median(), d[2].median(), d[2].median() / d[1].median() if d[1].median() != 0 else np.nan,
            len(d1), float(np.median(d1[2] / d1[1])) if len(d1) else np.nan))
# same-sky paired difference (supplementary, 1062-specific)
ids = T.index[(T.sat == True) & (T.ab <= 19)]
d = piv.loc[piv.index.intersection(ids)].dropna(subset=[1, 2])
if len(d):
    P("SAME-SKY PAIRED DIFF sat AB<=19: median(F2-F1)=%.1f nJy (n=%d), median F1=%.1f" % (float((d[2] - d[1]).median()), len(d), float(d[1].median())))
# power law (binned)
for abmax in (19, 21):
    pts = []
    for b, g in cen[cen.lag == 1].groupby("ab_bin"):
        gg = g[g.ab <= abmax]; wm, we, be, med, p16, p84, n = wstat(gg)
        if n >= 20 and wm > 0: pts.append((np.median(gg.kron), wm, max(we, be)))
    if len(pts) >= 3:
        x = np.log10([p[0] for p in pts]); y = np.log10([p[1] for p in pts])
        ye = np.array([p[2] / p[1] / np.log(10) for p in pts])
        xm = np.average(x, weights=1 / ye**2); ym = np.average(y, weights=1 / ye**2)
        slope = np.sum((x - xm) * (y - ym) / ye**2) / np.sum((x - xm)**2 / ye**2)
        serr = np.sqrt(1 / np.sum((x - xm)**2 / ye**2))
        P("POWERLAW lag1 binned AB<=%d: slope dlogF/dlogKron = %.3f +- %.3f (n_bins=%d)" % (abmax, slope, serr, len(pts)))
# inferred single-illumination decomposition (frozen model; 0.65 STATED from published 1084 shape)
w1, e1, b1, n1 = get("SAT centre lag=1 AB<=19")
w2, e2, b2, n2 = get("SAT centre lag=2 AB<=19")
if np.isfinite(w1) and np.isfinite(w2):
    f2 = w2 / 1.65; f1 = w1 - f2
    P("INFERRED single-illumination (sat AB<=19, frozen model R1*=f1+f2, R2*=f2+f3, f3/f2=0.65 published):")
    P("  f1 = %.4e +- %.2e ; f2 = %.4e +- %.2e  (measured R1*=%.4e R2*=%.4e)" % (
        f1, max(e1, b1), f2, max(e2, b2) / 1.65, w1, w2))
    P("  published comparison STATED not re-measured: 1084 (297s) sat16-18 lag1 1.15e-4; 1049 (60s) 4.7e-5;")
    P("  published lag2/lag1 0.20, lag3/lag1 0.13; 1062 exptime 306.76s (F062-F158) / 407.96s (F184)")
# positive controls
Mc = M[M.kind == "control"].merge(C, left_on="target_row", right_index=True, suffixes=("", "_c"), how="left")
rec = (Mc.flux02 > 3 * Mc.err02)
P("POSITIVE CONTROLS: %d measured, %d with flux>3sigma (recovery %.3f); median R=%.4e" % (
    len(Mc), int(rec.sum()), float(rec.mean()) if len(Mc) else np.nan,
    float(np.nanmedian(Mc.flux02 / Mc.kron)) if len(Mc) else np.nan))
Mc.to_csv(W + "controls_measured.csv", index=False)
# planted
try:
    pl = pd.read_csv(W + "planted_proof.csv")
    rv = (pl.measured_nJy / pl.expected_nJy).to_numpy()
    P("PLANTED: n=%d median recovered/expected=%.4f 16-84=[%.4f,%.4f]" % (len(pl), float(np.median(rv)), *np.percentile(rv, [16, 84])))
except Exception as e:
    P("PLANTED read FAILED", repr(e))
# growth diagnostic
d = cen[(cen.lag == 1) & (cen.sat == True) & (cen.flux02 > 3 * cen.err02)]
if len(d): P("GROWTH lag1 sat detected: median flux04/flux02=%.3f n=%d" % (float(np.median(d.flux04 / d.flux02)), len(d)))
# sky diagnostic centre vs shifted (bleed-trail check)
for lag in (1, 2):
    sc = A[(A.lag == lag) & A.clean]
    P("SKY lag=%d: median sky centre=%.2f nJy/px shiftA=%.2f shiftB=%.2f (n=%d)" % (
        lag, float(sc[sc["shift"] == "centre"].sky.median()), float(sc[sc["shift"] == "shiftA"].sky.median()),
        float(sc[sc["shift"] == "shiftB"].sky.median()), int((sc["shift"] == "centre").sum())))

# ---------------- frozen gates G1-G5 ----------------
P("")
g = open(W + "gates.txt", "w")
def GP(s):
    P(s); g.write(s + "\n")
# G1 shifted controls ~0 within 3 sigma
g1_pass = True
for lag in (1, 2):
    for sh in ("shiftA", "shiftB"):
        wm, we, be, n = get("%s lag=%d AB<=19" % (sh, lag))
        ok = np.isfinite(wm) and abs(wm) < 3 * max(we, be)
        g1_pass &= bool(ok)
        GP("G1 %s lag=%d: wmean=%.3e sig=%.3e -> %s" % (sh, lag, wm, max(we, be), "PASS" if ok else "FAIL"))
GP("G1 overall (shifted controls consistent with 0 at 3 sigma): %s" % ("PASS" if g1_pass else "FAIL"))
# G2 far-lag null
w3, e3, b3, n3 = get("ALL centre lag=3 AB<=19")
w2a, e2a, b2a, n2a = get("ALL centre lag=2 AB<=19")
cons0 = np.isfinite(w3) and abs(w3) < 3 * max(e3, b3)
below = np.isfinite(w3) and np.isfinite(w2a) and w3 < w2a
g2 = bool(cons0 or below)
GP("G2 far-lag: centre wmean=%.3e sig=%.3e (consistent-with-0 %s; below lag-2 %s) -> %s" % (
    w3, max(e3, b3) if np.isfinite(e3) else np.nan, cons0, below, "PASS" if g2 else "FAIL"))
# G3 positive controls >=80%
g3 = bool(len(Mc) and rec.mean() >= 0.80)
GP("G3 positive controls: recovery %.3f (n=%d) -> %s" % (float(rec.mean()) if len(Mc) else np.nan, len(Mc), "PASS" if g3 else "FAIL"))
# G4 planted
try:
    med_rv = float(np.median(rv))
    g4 = 0.9 <= med_rv <= 1.1
except Exception:
    med_rv = np.nan; g4 = False
GP("G4 planted: median recovered/expected=%.4f -> %s" % (med_rv, "PASS" if g4 else "FAIL"))
# G5 headline signal
w1s, e1s, b1s, n1s = get("SAT centre lag=1 AB<=19")
sh_pool = A[(A.lag == 1) & (A.clean) & (A["shift"].isin(["shiftA", "shiftB"])) & (A.ab <= 19)]
wm_sh, we_sh, be_sh, med_sh, p16s, p84s, n_sh = wstat(sh_pool)
sig1 = max(e1s, b1s); sig_sh = max(we_sh, be_sh)
g5a = np.isfinite(w1s) and w1s > 3 * sig1
g5b = np.isfinite(w1s) and np.isfinite(wm_sh) and (w1s - wm_sh) > 3 * np.hypot(sig1, sig_sh)
GP("G5 headline: sat lag1 centre wmean=%.4e sig=%.2e (>3sig %s); shifted pooled=%.3e sig=%.2e; diff>3sig %s -> %s" % (
    w1s, sig1, g5a, wm_sh, sig_sh, g5b, "PASS" if (g5a and g5b) else "FAIL"))
GP("OVERALL: %s" % ("ALL GATES PASS" if (g1_pass and g2 and g3 and g4 and g5a and g5b) else "SEE GATE LINES ABOVE"))
g.close(); out.close()
print(open(W + "gates.txt").read())
