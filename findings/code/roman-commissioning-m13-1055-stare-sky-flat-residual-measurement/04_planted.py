"""muse_m13skyflat 04_planted: frozen planted recovery (RULES.md).

Plant P(u,v)=1e-3*(u^2-v^2)/2 on f32 grids of ALL exposures of the first
measurable primary (filt,det) in sorted order; rerun aggregation;
PASS iff corr(differential grand map, P binned) >= 0.9 AND RMS ratio in
[0.5,2.0]. Null plant P=0 on the next primary group.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

W = "work/muse_m13skyflat"
UU = (np.arange(32) * 128.0 + 64.0 - 2043.5) / 2043.5
Ug, Vg = np.meshgrid(UU, UU)
P32 = 1e-3 * (Ug ** 2 - Vg ** 2) / 2.0


def plane_fit(G):
    ys, xs = np.where(np.isfinite(G))
    u = Ug[ys, xs]; v = Vg[ys, xs]
    A = np.column_stack([np.ones_like(u), u, v])
    coef, *_ = np.linalg.lstsq(A, G[ys, xs], rcond=None)
    return float(coef[0]), float(coef[1]), float(coef[2])


def fgrid(G):
    a, bx, by = plane_fit(G)
    return (G - (a + bx * Ug + by * Vg)) / a


def arcmin_map(f32):
    out = np.full((8, 8), np.nan)
    for I in range(8):
        for J in range(8):
            sub = f32[4 * I:4 * I + 4, 4 * J:4 * J + 4]
            if int(np.isfinite(sub).sum()) >= 8:
                out[I, J] = float(np.nanmedian(sub))
    return out


def pear(a, b):
    m = np.isfinite(a) & np.isfinite(b)
    aa, bb = a[m], b[m]
    return float(np.corrcoef(aa, bb)[0, 1]), int(m.sum())


def load_group(filt, det):
    f = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str})
    f = f[(f["status"] == "OK") & (f["filt"] == filt) & (f["det"] == det)].copy()
    f["badq_s"] = f["badq"].fillna("").astype(str).str.strip()
    f = f[f["badq_s"] != "BADQ"].drop_duplicates(subset=["exp", "det", "filt"], keep="last")
    f = f.sort_values(["date", "start", "exp"])
    Gs = []
    for r in f.itertuples():
        z = np.load(f"{W}/grids/{r.exp}_{r.det}_{str(r.filt).lower()}.npz")
        Gs.append(z["G"])
    return f, Gs


def grand_map(Gs, plant):
    maps = []
    for G in Gs:
        fv = fgrid(G) + plant
        maps.append(arcmin_map(fv))
    with np.errstate(invalid="ignore"):
        return np.nanmean(np.stack(maps), axis=0)


def main():
    R = pd.read_csv(f"{W}/maps_summary.csv")
    prim = R[R["measurable_primary"] == True].sort_values(["filt", "det"]).reset_index(drop=True)
    if len(prim) < 2:
        print("planted: fewer than 2 measurable primary groups; cannot run as frozen")
        open(f"{W}/planted_report.txt", "w").write("planted NOT RUN: <2 measurable primary groups\n")
        return
    lines = []
    # main plant on first group
    g0 = prim.iloc[0]
    f0, Gs0 = load_group(g0["filt"], g0["det"])
    base0 = grand_map(Gs0, 0.0)
    pl0 = grand_map(Gs0, P32)
    diff0 = pl0 - base0
    Pb = arcmin_map(P32)
    c, nbin = pear(diff0, Pb)
    ratio = float(np.sqrt(np.nanmean(diff0[np.isfinite(diff0)] ** 2)) / np.sqrt(np.mean(Pb[np.isfinite(Pb)] ** 2)))
    passed = bool(c >= 0.9 and 0.5 <= ratio <= 2.0)
    lines.append(f"plant group {g0['filt']} {g0['det']} n_exp={len(Gs0)} dates={sorted(set(f0['date']))}")
    lines.append(f"corr(diff,P)={c:.4f} over {nbin} bins; RMS ratio={ratio:.4f}; PASS={passed} (frozen: corr>=0.9, ratio in [0.5,2.0])")
    # null plant on next group
    g1 = prim.iloc[1]
    f1, Gs1 = load_group(g1["filt"], g1["det"])
    base1 = grand_map(Gs1, 0.0)
    null1 = grand_map(Gs1, 0.0)
    dnull = null1 - base1
    rmsnull = float(np.sqrt(np.nanmean(dnull[np.isfinite(dnull)] ** 2))) if np.isfinite(dnull).any() else np.nan
    lines.append(f"null-plant group {g1['filt']} {g1['det']} n_exp={len(Gs1)} differential RMS={rmsnull:.3e} (0 by construction, reported)")
    lines.append("PLANTED PASS" if passed else "PLANTED FAIL")
    txt = "\n".join(lines)
    open(f"{W}/planted_report.txt", "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
