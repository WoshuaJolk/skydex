"""muse_bulgeskyflat 04_planted: frozen injection recovery (RULES.md).

P = 1e-3*(u^2-v^2)/2 on the 32x32 grid into ALL exposures of one group
(F146,wfi07 if measurable else first measurable sorted), identical
aggregation (>=ceil(2n/3) validity). PASS iff corr>=0.9 and ratio in
[0.5,2.0]. Null plant P=0 reported."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import importlib.util
import numpy as np, pandas as pd

spec = importlib.util.spec_from_file_location("a03", "code/muse_bulgeskyflat/03_analyze.py")
a03 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a03)
W = "work/muse_bulgeskyflat"
P32 = 1e-3 * (a03.Ug ** 2 - a03.Vg ** 2) / 2.0


def run_case(gk, inject):
    filt, det = gk
    fn = pd.read_csv(f"{W}/frames_new.csv", dtype={"exp": str})
    F = fn[fn["status"] == "OK"].copy()
    F["badq_s"] = F["badq"].fillna("").astype(str).str.strip()
    F = F[F["badq_s"] != "BADQ"]
    sel = F[(F.filt == filt) & (F.det == det)].sort_values("start")
    maps = []
    for r in sel.itertuples():
        p = f"{W}/grids/{r.exp}_{r.det}_{str(r.filt).lower()}.npz"
        if not os.path.exists(p):
            continue
        fg = a03.fgrid(np.load(p)["G"])
        maps.append(a03.arcmin_map(fg + (P32 if inject else 0.0)))
    if not maps:
        return None, None
    agg = a03.aggregate(np.stack(maps))
    return agg["mean8"], agg["valid"]


def evaluate(gk, label):
    real, valid = run_case(gk, inject=False)
    plant, _ = run_case(gk, inject=True)
    if real is None or valid is None or valid.sum() < 40:
        return dict(case=label, filt=gk[0], det=gk[1], status="NOT-MEASURABLE")
    diff = plant - real
    P8 = a03.arcmin_map(P32)
    v = valid & np.isfinite(P8) & np.isfinite(diff)
    corr = a03.pear(diff[v], P8[v])
    ratio = a03.rms(diff[v]) / a03.rms(P8[v])
    ok = np.isfinite(corr) and corr >= 0.9 and np.isfinite(ratio) and 0.5 <= ratio <= 2.0
    return dict(case=label, filt=gk[0], det=gk[1], n_bins=int(v.sum()),
                rms_P_1e3=a03.rms(P8[v]) * 1e3, corr_vs_P=corr, amplitude_ratio=ratio,
                status=("PASS" if ok else "FAIL"))


def main():
    M = pd.read_csv(f"{W}/maps_summary.csv")
    meas = M[M.measurable == True]
    primary = ("F146", "wfi07")
    if not ((meas.filt == "F146") & (meas.det == "wfi07")).any():
        cand = meas.sort_values(["filt", "det"])
        primary = (str(cand.iloc[0].filt), str(cand.iloc[0].det))
    rows = [evaluate(primary, "planted")]
    nullgk = ("F146", "wfi07") if primary != ("F146", "wfi07") else None
    if nullgk is None:
        cand = meas[meas.filt == "F146"].sort_values("det")
        nullgk = (str(cand.iloc[0].filt), str(cand.iloc[0].det)) if len(cand) else primary
    rows.append(dict(case="null-plant-P0", filt=nullgk[0], det=nullgk[1], rms_P_1e3=0.0,
                     corr_vs_P=np.nan,
                     status="REPORTED (differential RMS 0 by construction; operative null = C1 shuffle)"))
    out = pd.DataFrame(rows)
    out.to_csv(f"{W}/planted.csv", index=False)
    txt = out.to_string(index=False)
    open(f"{W}/planted_report.txt", "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
