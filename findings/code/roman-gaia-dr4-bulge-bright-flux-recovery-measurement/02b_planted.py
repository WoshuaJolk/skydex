import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import sys
import numpy as np, pandas as pd
sys.path.insert(0, "./code/muse_bulgebrightflux")
from calio import read_cal
from est import measure_stamp, C
from l4io import read_remote_parquet_columns

ROOT = "."
W = f"{ROOT}/work/muse_bulgebrightflux"
CLIP = 2e5
exps = pd.read_csv(f"{W}/exposures_selected.csv")
# frozen groups: first core exp per core filter present + f062 otherfilter representative
groups = []
for filt in ("f146", "f087", "f213"):
    g = exps[(exps.filt == filt) & (exps.kind_exp == "core")].sort_values("start")
    if len(g): groups.append(g.iloc[0])
g062 = exps[exps.filt == "f062"].sort_values("start")
if len(g062): groups.append(g062.iloc[0])
sizes = {}
with open(f"{ROOT}/data/index/keys.tsv") as fh:
    for line in fh:
        if line.startswith("roman/public/1054/L4/") and "_cat.parquet" in line:
            p = line.rstrip("\n").split("\t"); sizes[p[0]] = int(p[2])

def build_mask(cx, cy, nx, ny):
    mask = np.zeros((401, 401), bool)
    sel = np.where((np.abs(nx - cx) <= C + 5) & (np.abs(ny - cy) <= C + 5))[0]
    for i in sel:
        dx = int(round(nx[i] - cx)); dy = int(round(ny[i] - cy))
        if abs(dx) < 9 and abs(dy) < 9: continue
        y0, y1 = max(0, C + dy - 4), min(401, C + dy + 5); x0, x1 = max(0, C + dx - 4), min(401, C + dx + 5)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        mask[y0:y1, x0:x1] |= (xx - (C + dx)) ** 2 + (yy - (C + dy)) ** 2 <= 16
    mask[C - 8:C + 9, C - 8:C + 9] = False
    return mask

_yy2, _xx2 = np.mgrid[-C:C+1, -C:C+1]
_R22 = _xx2**2 + _yy2**2
def local_sky2(raw, mask):
    sel = np.isfinite(raw) & (~mask) & (_R22 > 50*50)
    return float(np.median(raw[sel])) if sel.any() else float(np.nanmedian(raw[np.isfinite(raw)]))
rows = []
yy, xx = np.mgrid[-200:201, -200:201]
gauss = np.exp(-(xx ** 2 + yy ** 2) / (2 * 1.6 ** 2)); gauss *= 1e7 / gauss.sum()
for e in groups:
    exp, filt, det = str(e.exp), str(e.filt), 5
    lkey = f"roman/public/1054/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf"
    arr, meta = read_cal(lkey, names=("data", "dq"), nchunk=3)
    img = arr["data"].astype(float) * meta["njy_per_pix"]
    sky = float(np.nanmedian(img[np.isfinite(img)]))
    k = f"roman/public/1054/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
    c, meta2, nb = read_remote_parquet_columns(k, sizes[k], ["x_psf", "y_psf"])
    nx, ny = np.asarray(c["x_psf"], float), np.asarray(c["y_psf"], float)
    ok = np.isfinite(nx) & np.isfinite(ny); nx, ny = nx[ok], ny[ok]
    # Amendment A1: centre maximising min catalogue distance on a 100px grid, margin 300..3788
    best = None
    for cy in range(300, 3789, 100):
        for cx in range(300, 3789, 100):
            dmin = float(np.min((nx - cx) ** 2 + (ny - cy) ** 2))
            if best is None or dmin > best[0]: best = (dmin, cx, cy)
    dmin, cx, cy = best
    mask0 = build_mask(cx, cy, nx, ny)
    for lab, clipped in (("unsat", False), ("clipped", True)):
        im2 = img.copy()
        sub = im2[cy - 200:cy + 201, cx - 200:cx + 201]
        planted = sub + gauss
        if clipped: planted = np.minimum(planted, sky + CLIP)
        im2[cy - 200:cy + 201, cx - 200:cx + 201] = planted
        raw0 = img[cy - 200:cy + 201, cx - 200:cx + 201]
        stamp = im2[cy - 200:cy + 201, cx - 200:cx + 201] - local_sky2(raw0, mask0)
        m = measure_stamp(stamp, mask0)
        rows.append(dict(filt=filt, exp=exp, det=det, case=lab, cx=int(cx), cy=int(cy), mindist_px=float(np.sqrt(dmin)),
                         injected=1e7, clip_level=CLIP, **{kk: m[kk] for kk in ("F5","F40","F100","F_tot","F_tot_x")}))
        print(filt, lab, "F_tot/injected=", m["F_tot"]/1e7, "mindist_px=", float(np.sqrt(dmin)), flush=True)
out = pd.DataFrame(rows); out["frac_tot"] = out.F_tot / out.injected
out.to_csv(f"{W}/planted_proof.csv", index=False)
with open(f"{W}/planted_summary.txt", "w") as f:
    f.write(f"clip level={CLIP:.1f} nJy/pix (frozen in RULES)\n")
    f.write(out.to_string(index=False) + "\n")
    u = out[out.case=="unsat"].frac_tot; cl = out[out.case=="clipped"].frac_tot
    f.write(f"unsat F_tot frac median={u.median():.4f} range={u.min():.4f}-{u.max():.4f} (diagnostic: large-aperture bulge crowding contamination, Amendment A5; small-radius pass is F5 in planted_proof.csv)\n")
    f.write(f"clipped frac median={cl.median():.4f} range={cl.min():.4f}-{cl.max():.4f} (expect < unsat)\n")
print(open(f"{W}/planted_summary.txt").read())
