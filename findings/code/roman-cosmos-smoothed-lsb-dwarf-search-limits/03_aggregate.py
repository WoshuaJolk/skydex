import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd
OUT = "work/muse_cosmodwarf"
foot = pd.read_csv(f"{OUT}/results/footprint.csv", dtype={"cell": str})
counts_l, surv_l, pix_l, cell_l, ascii_parts = [], [], [], [], []
missing = []
for cell in foot.cell:
    for kind, lst in (("counts", counts_l), ("survivors", surv_l), ("pixel", pix_l), ("cellstat", cell_l)):
        p = f"{OUT}/results/parts/{'cellstat' if kind=='cellstat' else kind}_{cell}.csv"
        if os.path.exists(p):
            try:
                d = pd.read_csv(p, dtype={"prog": str, "cell": str})
            except pd.errors.EmptyDataError:
                d = pd.DataFrame()
            if len(d):
                lst.append(d)
        elif kind == "pixel":
            missing.append(cell)
    ap = f"{OUT}/results/parts/ascii_{cell}.txt"
    if os.path.exists(ap):
        ascii_parts.append(open(ap).read())
counts = pd.concat(counts_l, ignore_index=True) if counts_l else pd.DataFrame()
surv = pd.concat(surv_l, ignore_index=True) if surv_l else pd.DataFrame()
pix = pd.concat(pix_l, ignore_index=True) if pix_l else pd.DataFrame()
cells = pd.concat(cell_l, ignore_index=True) if cell_l else pd.DataFrame()
if len(surv):
    surv["pid"] = [f"{c}__x{int(round(x))}_y{int(round(y))}" for c, x, y in zip(surv.cell, surv.x_sp, surv.y_sp)]
    surv["sid"] = [f"S{i:05d}" for i in range(len(surv))]
    if len(pix):
        m = dict(zip(surv.pid, surv.sid))
        pix["sid"] = pix.pid.map(m)
        pix = pix[pix.sid.notna()].copy()
counts.to_csv(f"{OUT}/results/counts.csv", index=False)
cells.to_csv(f"{OUT}/results/cells.csv", index=False)
if len(surv):
    surv.to_csv(f"{OUT}/results/survivors.csv", index=False)
if len(pix):
    pix.to_csv(f"{OUT}/results/pixel_classifications.csv", index=False)
open(f"{OUT}/results/ascii_stamps.txt", "w").write("\n".join(ascii_parts))
ok = cells[cells.status == "ok"] if len(cells) and "status" in cells else cells
area_tot = float(ok.valid_area_deg2.sum()) if len(ok) else np.nan
print(f"cells ok={len(ok)}/{len(foot)} missing_pixel_parts={len(missing)} failed={int((cells.status!='ok').sum()) if len(cells) else '?'}")
print(f"area total (per-cell sum)={area_tot:.4f} deg2")
if len(counts):
    ded = counts[counts.kernel == "dedup"]
    piv = ded.groupby(["mode", "thresh"])["n"].sum().unstack(0)
    print("deduped pooled:"); print(piv.to_string())
    pk = counts[counts.kernel != "dedup"].groupby(["kernel", "mode", "thresh"])["n"].sum().unstack(0)
    print("per-kernel pooled:"); print(pk.to_string())
if len(surv):
    print(f"survivors total={len(surv)}")
if len(pix):
    print("pixel classes:", pix.class_op.value_counts().to_dict())
    print("provisional D+C1:", int(((pix.class_op == "D") & (pix.C1_pass == True)).sum()))
