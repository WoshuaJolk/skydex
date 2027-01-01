#!/usr/bin/env python3
"""Analysis (RULES.md frozen): DQ-only exclusion, Tier A primary
(HOT|WARM|DO_NOT_USE union in the single exposure) and Tier B sensitivity
(HOT|WARM only), clean counts, net rates per detector and pooled, DQ
recovery, sig bins. Heterogeneity chi2 diagnostic only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob
import numpy as np, pandas as pd
from scipy import stats
WORK = "work/muse_1026cosmic"
files = sorted(glob.glob(f"{WORK}/chunks/*.npz")); print("chunks", len(files), flush=True)
assert len(files) == 18, f"expected 18, found {len(files)}"
H = W = 4088
rows = []; clean_rows = []; ustats = []
for f in files:
    z = np.load(f)
    d = int(z["det"]); exp = str(z["exp"]); filt = str(z["filt"])
    hw = np.zeros((H, W), bool); hw[z["hw_y"], z["hw_x"]] = True
    dn = np.zeros((H, W), bool); dn[z["dn_y"], z["dn_x"]] = True
    unionA = hw | dn
    areas = {"A": int(z["valid_count"] - unionA.sum()), "B": int(z["valid_count"] - hw.sum())}
    ustats.append(dict(det=d, exp=exp, filt=filt, exptime=float(z["exptime"]), valid_count=int(z["valid_count"]),
                       n_hotwarm=int(hw.sum()), n_dnu=int(dn.sum()), n_overlap=int((hw & dn).sum()),
                       unionA=int(unionA.sum()), areaA=areas["A"], areaB=areas["B"], n_seed=int(len(z["seed_y"]))))
    rec = dict(file=os.path.basename(f), det=d, exp=exp, filt=filt, exptime=float(z["exptime"]),
               valid_count=int(z["valid_count"]), n_hw=int(hw.sum()), n_dnu=int(dn.sum()),
               n_real_raw=int(z["n_real"]), n_inv_raw=int(z["n_inv"]), fetch_mode=str(z["mode"]))

    def keep(mask, prefix):
        starts = z[prefix + "_pix_start"]; py = z[prefix + "_pix_y"]; px = z[prefix + "_pix_x"]
        k = np.ones(len(z[prefix + "_y"]), bool)
        for i in range(len(k)):
            a, b = int(starts[i]), int(starts[i + 1])
            if mask[py[a:b], px[a:b]].any(): k[i] = False
        return k

    for tier, mask in [("A", unionA), ("B", hw)]:
        kr = keep(mask, "r"); ki = keep(mask, "i"); dqpk = z["r_dq_peak"][kr].astype(np.uint64)
        rec[f"area_{tier}"] = areas[tier]
        rec[f"n_real_{tier}"] = int(kr.sum()); rec[f"n_inv_{tier}"] = int(ki.sum())
        rec[f"jump_any_{tier}"] = int(z["r_dq_any_jump"][kr].sum())
        rec[f"jump_peak_{tier}"] = int(((dqpk & 4) != 0).sum())
        rec[f"dnu_peak_{tier}"] = int(((dqpk & 1) != 0).sum())
        rec[f"outlier_peak_{tier}"] = int(((dqpk & 128) != 0).sum())
        rec[f"persistence_peak_{tier}"] = int(((dqpk & 32) != 0).sum())
        rec[f"inv_jump_any_{tier}"] = int(z["i_dq_any_jump"][ki].sum())
        rec[f"sig_bins_{tier}"] = ";".join(str(int(((z["r_sigN"][kr] >= lo) & (z["r_sigN"][kr] < hi)).sum())) for lo, hi in [(12, 20), (20, 40), (40, 100), (100, 1e18)])
        rec[f"inv_sig_bins_{tier}"] = ";".join(str(int(((z["i_sigN"][ki] >= lo) & (z["i_sigN"][ki] < hi)).sum())) for lo, hi in [(12, 20), (20, 40), (40, 100), (100, 1e18)])
        rec[f"npix_dist_{tier}"] = ";".join(str(int((z["r_npix"][kr] == kk).sum())) for kk in [1, 2, 3, 4, 5, 6])
        if tier == "A":
            rec["area_pix"] = areas[tier]; rec["n_real_clean"] = int(kr.sum()); rec["n_inv_clean"] = int(ki.sum())
            for i in np.nonzero(kr)[0]:
                clean_rows.append(dict(exp=exp, filt=filt, det=d, y=int(z["r_y"][i]), x=int(z["r_x"][i]),
                                       sigN=float(z["r_sigN"][i]), sigB=float(z["r_sigB"][i]), npix=int(z["r_npix"][i])))
    rows.append(rec)
    print(f"wfi{d:02d} A: real={rec['n_real_clean']} inv={rec['n_inv_clean']} area={areas['A']} | "
          f"B: real={rec['n_real_B']} inv={rec['n_inv_B']} area={areas['B']} exptime={float(z['exptime']):.5f}", flush=True)

df = pd.DataFrame(rows).sort_values("det").reset_index(drop=True)
df.to_csv(f"{WORK}/per_detexp.csv", index=False)
pd.DataFrame(clean_rows).to_csv(f"{WORK}/clean_clusters.csv", index=False)
pd.DataFrame(ustats).to_csv(f"{WORK}/static_unions.csv", index=False)

def rate(g, tier):
    N = int(g[f"n_real_{tier}"].sum()); I = int(g[f"n_inv_{tier}"].sum())
    A = float((g[f"area_{tier}"] * g.exptime).sum()); net = N - I; err = np.sqrt(N + I)
    return dict(N=N, I=I, net=net, net_rate=net / A * 1e6, err_rate=err / A * 1e6, raw_rate=N / A * 1e6, A_pixs=A)

summ = []
for tier in ["A", "B"]:
    for d, g in df.groupby("det"):
        r = rate(g, tier); r.update(group=f"detector_{tier}", det=int(d)); summ.append(r)
    r = rate(df, tier); r.update(group=f"pooled_{tier}"); summ.append(r)
S = pd.DataFrame(summ); S.to_csv(f"{WORK}/rates.csv", index=False)

sa = S[S.group == "detector_A"]; chi2 = float((((sa.net_rate - S[S.group == 'pooled_A'].iloc[0].net_rate) / sa.err_rate) ** 2).sum()) if (sa.err_rate > 0).all() else float("nan")
poolA = S[S.group == "pooled_A"].iloc[0]; poolB = S[S.group == "pooled_B"].iloc[0]
lines = []
jm = lambda t, c: int(df[c + "_" + t].sum())
lines.append(f"Tier A (PRIMARY, DQ HOT|WARM|DO_NOT_USE single-exposure union): pooled detexp=18 N={poolA.N} I={poolA.I} net={poolA.net} net_rate={poolA.net_rate:.4f} +- {poolA.err_rate:.4f} raw={poolA.raw_rate:.4f} per 1e6 pix-s; jump_any={jm('A','jump_any')}/{poolA.N} jump_peak={jm('A','jump_peak')} dnu_peak={jm('A','dnu_peak')} (0 by construction) outlier={jm('A','outlier_peak')} persistence={jm('A','persistence_peak')} inv_jump_any={jm('A','inv_jump_any')}")
lines.append(f"Tier B (SENSITIVITY, HOT|WARM only, upper bound): pooled N={poolB.N} I={poolB.I} net={poolB.net} net_rate={poolB.net_rate:.4f} +- {poolB.err_rate:.4f} raw={poolB.raw_rate:.4f} per 1e6 pix-s; jump_any={jm('B','jump_any')} jump_peak={jm('B','jump_peak')} dnu_peak={jm('B','dnu_peak')} outlier={jm('B','outlier_peak')} persistence={jm('B','persistence_peak')} inv_jump_any={jm('B','inv_jump_any')}")
cont = "CONTAMINATION: pooled Tier-A net <= 0" if poolA.net <= 0 else "pooled Tier-A net > 0"
negd = sa[sa.net <= 0]
lines.append(cont + (f"; detectors with Tier-A net<=0 (upper bounds): {negd.det.astype(int).tolist()}" if len(negd) else "; no detector has Tier-A net<=0"))
if np.isfinite(chi2):
    lines.append(f"heterogeneity diagnostic: chi2(pooled Tier-A rate vs per-detector, 17 dof) = {chi2:.1f} p={stats.chi2.sf(chi2, 17):.3g} (descriptive only; no constancy claim possible with one exposure)")
for r in sa.itertuples():
    g = df[df.det == r.det]
    sb = ";".join(map(str, np.array([list(map(int, s.split(";"))) for s in g.sig_bins_A]).sum(axis=0)))
    ib = ";".join(map(str, np.array([list(map(int, s.split(";"))) for s in g.inv_sig_bins_A]).sum(axis=0)))
    lines.append(f"detector wfi{int(r.det):02d} TierA: N={int(r.N)} I={int(r.I)} net={int(r.net)} net_rate={r.net_rate:.4f} +- {r.err_rate:.4f} raw={r.raw_rate:.4f} jump_any={int(g.jump_any_A.sum())}/{int(r.N)} sig_real=[{sb}] sig_inv=[{ib}] exptime={g.exptime.iloc[0]:.5f}")
open(f"{WORK}/summary_numbers.txt", "w").write("\n".join(lines) + "\n")
for ln in lines: print(ln, flush=True)
print("ANALYZE_DONE", flush=True)
