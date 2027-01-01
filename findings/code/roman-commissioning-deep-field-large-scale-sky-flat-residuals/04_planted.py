"""muse_skyflat 04_planted: frozen injection recovery test (RULES.md).

Plants P(u,v) = 1e-3*(u^2 - v^2)/2 on the 32x32 block grid into ALL dates
of ONE (prog, filt, det) = (1084, F158, wfi07) (fallback: first measurable
in sorted order), reruns the identical aggregation, and reports:
corr(differential mean arcmin map, arcmin-binned P) and
RMS(differential)/RMS(P). PASS iff corr >= 0.9 and ratio in [0.5, 2.0].
Null plant P=0 on (1049, F062, wfi07) (same fallback): differential RMS
reported (must be ~0 by construction; operative null is the C1 shuffle).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import importlib.util
import numpy as np, pandas as pd

spec = importlib.util.spec_from_file_location("a03", "code/muse_skyflat/03_analyze.py")
a03 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a03)
W = "work/muse_skyflat"

P32 = 1e-3 * (a03.Ug ** 2 - a03.Vg ** 2) / 2.0


def arcmin_of(P):
    return a03.arcmin_map(P)


def run_case(gk, inject):
    """aggregate mean arcmin map for gk with (+-) P added to f grids."""
    prog, filt, det = gk
    fr = pd.read_csv(f"{W}/frames_reuse.csv", dtype={"exp": str})
    fn = pd.read_csv(f"{W}/frames_new.csv", dtype={"exp": str})
    cols = ["prog", "filt", "date", "exp", "det", "status", "badq"]
    f = pd.concat([fr[[c for c in cols if c in fr.columns]],
                   fn[[c for c in cols if c in fn.columns]]], ignore_index=True)
    f["prog"] = f["prog"].astype(int)
    F = f[f["status"] == "OK"].copy()
    F["badq_s"] = F["badq"].fillna("").astype(str).str.strip()
    F = F[F["badq_s"] != "BADQ"]
    sel = F[(F.prog == prog) & (F.filt == filt) & (F.det == det)].sort_values("date")
    dates = sorted(sel["date"].unique())
    maps = []
    for d in dates:
        r = sel[sel["date"] == d].iloc[0]
        name = f"{r.exp}_{r.det}_{str(r.filt).lower()}.npz"
        p = None
        for sub in ("reuse_grids", "grids"):
            if os.path.exists(f"{W}/{sub}/{name}"):
                p = f"{W}/{sub}/{name}"
                break
        if p is None:
            return None, None
        G = np.load(p)["G"]
        fg = a03.fgrid(G)
        maps.append(a03.arcmin_map(fg + (P32 if inject else 0.0)))
    A8 = np.stack(maps)
    valid = np.all(np.isfinite(A8), axis=0)
    m = np.nanmean(A8, axis=0); m[~valid] = np.nan
    return m, valid


def evaluate(gk, label):
    real, valid = run_case(gk, inject=False)
    plant, _ = run_case(gk, inject=True)
    if real is None or plant is None or valid is None or valid.sum() < 40:
        return dict(case=label, prog=gk[0], filt=gk[1], det=gk[2], status="NOT-MEASURABLE")
    diff = plant - real
    P8 = arcmin_of(P32)
    v = valid & np.isfinite(P8) & np.isfinite(diff)
    corr = a03.pear(diff[v], P8[v])
    ratio = a03.rms(diff[v]) / a03.rms(P8[v])
    ok = np.isfinite(corr) and corr >= 0.9 and np.isfinite(ratio) and 0.5 <= ratio <= 2.0
    return dict(case=label, prog=gk[0], filt=gk[1], det=gk[2], n_bins=int(v.sum()),
                rms_P_1e3=a03.rms(P8[v]) * 1e3, corr_vs_P=corr, amplitude_ratio=ratio,
                status=("PASS" if ok else "FAIL"))


def main():
    M = pd.read_csv(f"{W}/maps_summary.csv")
    meas = M[M.measurable == True] if "measurable" in M.columns else M
    primary = (1084, "F158", "wfi07")
    if not ((meas.prog == 1084) & (meas.filt == "F158") & (meas.det == "wfi07")).any():
        cand = meas.sort_values(["prog", "filt", "det"])
        primary = (int(cand.iloc[0].prog), str(cand.iloc[0].filt), str(cand.iloc[0].det))
    rows = [evaluate(primary, "planted")]
    nullgk = (1049, "F062", "wfi07")
    if not ((meas.prog == 1049) & (meas.filt == "F062") & (meas.det == "wfi07")).any():
        cand = meas[(meas.prog == 1049)].sort_values(["filt", "det"])
        if len(cand) == 0:
            cand = meas.sort_values(["prog", "filt", "det"])
        nullgk = (int(cand.iloc[0].prog), str(cand.iloc[0].filt), str(cand.iloc[0].det))
    r0 = run_case(nullgk, inject=False)
    rows.append(dict(case="null-plant-P0", prog=nullgk[0], filt=nullgk[1], det=nullgk[2],
                     rms_P_1e3=0.0, corr_vs_P=np.nan,
                     note="differential RMS is 0 by construction (P=0); operative null = C1 shuffle",
                     status="REPORTED"))
    out = pd.DataFrame(rows)
    out.to_csv(f"{W}/planted.csv", index=False)
    txt = out.to_string(index=False)
    open(f"{W}/planted_report.txt", "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
