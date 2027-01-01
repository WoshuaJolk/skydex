#!/usr/bin/env python3
"""Analysis (RULES.md frozen): per-(group,detector) static counts, DQ
recovery, converse fractions, inverted control, 1018 epoch stability."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, json
import numpy as np, pandas as pd

WORK = "work/muse_lmchotpixels"
rows = []
sets = {}  # (group,det) -> (set of (y,x), hw_any_mask aligned list?) keep coords arrays
for g in ("G1018A", "G1018B", "G1006"):
    for det in range(1, 19):
        z = np.load(f"{WORK}/units/{g}_wfi{det:02d}.npz")
        sy, sx = z["static_y"], z["static_x"]
        sc, hw, dnu, jp = z["static_seedc"], z["static_hw"], z["static_dnu"], z["static_jump"]
        n = len(sy)
        sizes = z["cluster_sizes"]
        hy, hx, hsc = z["hw_y"], z["hw_x"], z["hw_seedc"]
        dy, dx, dsc = z["dnu_y"], z["dnu_x"], z["dnu_seedc"]
        rows.append(dict(group=g, det=det, valid_avg=float(z["valid_sum"]) / 4,
            n_static=int(n), n_static4=int((sc >= 4).sum()), n_exact3=int((sc == 3).sum()),
            n_clusters=int(len(sizes)), size_median=float(np.median(sizes)) if len(sizes) else 0.0,
            size_max=int(sizes.max()) if len(sizes) else 0,
            frac_hw_any=float((hw >= 1).mean()) if n else 0.0,
            frac_hw3=float((hw >= 3).mean()) if n else 0.0,
            frac_dnu3=float((dnu >= 3).mean()) if n else 0.0,
            frac_dnu_any=float((dnu >= 1).mean()) if n else 0.0,
            frac_jump_any=float((jp >= 1).mean()) if n else 0.0,
            n_static_hwany=int((hw >= 1).sum()), n_static_nohw=int((hw == 0).sum()),
            n_hw_union=int(len(hy)), frac_hw_union_static=float((hsc >= 3).mean()) if len(hy) else 0.0,
            n_hw_static=int((hsc >= 3).sum()),
            n_dnustatic=int(len(dy)), frac_dnustatic_static=float((dsc >= 3).mean()) if len(dy) else 0.0,
            n_inv_static=int(len(z["inv_y"]))))
        sets[(g, det)] = (set(zip(sy.tolist(), sx.tolist())),
                          set(zip(sy[hw >= 1].tolist(), sx[hw >= 1].tolist())),
                          set(zip(sy[hw == 0].tolist(), sx[hw == 0].tolist())))
perdet = pd.DataFrame(rows)
perdet.to_csv(f"{WORK}/per_detector.csv", index=False)

def stab(det, which):
    A = sets[("G1018A", det)][which]; B = sets[("G1018B", det)][which]
    inter = len(A & B); union = len(A | B)
    return dict(det=det, subset=["full", "hw_any", "no_hw"][which], nA=len(A), nB=len(B), ninter=inter,
                jaccard=inter / union if union else 0.0,
                overlap_coef=inter / min(len(A), len(B)) if min(len(A), len(B)) else 0.0)

stab_rows = []
for which in (0, 1, 2):
    for det in range(1, 19):
        stab_rows.append(stab(det, which))
stab_df = pd.DataFrame(stab_rows)
stab_df.to_csv(f"{WORK}/epoch_stability.csv", index=False)

summary = {}
for g in ("G1018A", "G1018B", "G1006"):
    sub = perdet[perdet.group == g]
    summary[g] = dict(
        n_static=int(sub.n_static.sum()), n_static4=int(sub.n_static4.sum()), n_exact3=int(sub.n_exact3.sum()),
        n_clusters=int(sub.n_clusters.sum()),
        frac_hw_any=float(sub.n_static_hwany.sum() / max(sub.n_static.sum(), 1)),
        n_static_hwany=int(sub.n_static_hwany.sum()), n_static_nohw=int(sub.n_static_nohw.sum()),
        frac_hw3_weighted=float((sub.frac_hw3 * sub.n_static).sum() / max(sub.n_static.sum(), 1)),
        frac_dnu3_weighted=float((sub.frac_dnu3 * sub.n_static).sum() / max(sub.n_static.sum(), 1)),
        frac_jump_any_weighted=float((sub.frac_jump_any * sub.n_static).sum() / max(sub.n_static.sum(), 1)),
        n_hw_union=int(sub.n_hw_union.sum()), frac_hw_union_static=float(sub.n_hw_static.sum() / max(sub.n_hw_union.sum(), 1)),
        n_dnustatic=int(sub.n_dnustatic.sum()),
        frac_dnustatic_static=float((sub.frac_dnustatic_static * sub.n_dnustatic).sum() / max(sub.n_dnustatic.sum(), 1)),
        n_inv_static=int(sub.n_inv_static.sum()),
        det_min=int(sub.loc[sub.n_static.idxmin(), "det"]), det_min_n=int(sub.n_static.min()),
        det_max=int(sub.loc[sub.n_static.idxmax(), "det"]), det_max_n=int(sub.n_static.max()),
        det_median_n=float(sub.n_static.median()))

pooled = {}
for which, name in ((0, "full"), (1, "hw_any"), (2, "no_hw")):
    sub = stab_df[stab_df.subset == name]
    pooled[name] = dict(nA=int(sub.nA.sum()), nB=int(sub.nB.sum()), ninter=int(sub.ninter.sum()),
                        jaccard=float(sub.ninter.sum() / max((sub.nA + sub.nB - sub.ninter).sum(), 1)),
                        overlap_coef=float(sub.ninter.sum() / max(min(sub.nA.sum(), sub.nB.sum()), 1)))
summary["epoch1018_pooled"] = pooled

# sharp-cluster context from per_detexp
de = pd.read_csv(f"{WORK}/per_detexp.csv")
ctx = {}
for g in ("G1018A", "G1018B", "G1006"):
    sub = de[de.group == g]
    ctx[g] = dict(n_real=int(sub.n_real.sum()), n_inv=int(sub.n_inv.sum()),
                  pix_on_static=int(sub.real_pix_on_static.sum()), pix_tot=int(sub.real_pix_tot.sum()),
                  frac_pix_on_static=float(sub.real_pix_on_static.sum() / max(sub.real_pix_tot.sum(), 1)),
                  jump_any_frac=float(sub.jump_any.sum() / max(sub.n_real.sum(), 1)))
summary["sharp_context"] = ctx

json.dump(summary, open(f"{WORK}/summary.json", "w"), indent=1)
lines = []
lines.append("Per-detector table (per_detector.csv):"); lines.append(perdet.to_string(index=False))
lines.append("\nGroup summaries:"); lines.append(json.dumps(summary, indent=1))
lines.append("\nEpoch stability per detector:"); lines.append(stab_df.to_string(index=False))
open(f"{WORK}/summary_numbers.txt", "w").write("\n".join(lines) + "\n")
print(json.dumps(summary, indent=1))
print("ANALYZE_DONE")
