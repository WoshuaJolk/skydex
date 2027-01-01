import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
# Unique-sky accounting (smoothpfsc Amendment-2 precedent): the 398 chosen
# coadds may overlap on the sky across visit tessellations, so per-cell
# area/count sums can double-count. Rasterise valid superpixels onto a common
# tangent-plane grid for unique covered area, and sky-dedupe survivors within
# 10 arcsec (greedy, highest S/N first).
import sys, numpy as np, pandas as pd
sys.path.insert(0, "code/muse_cosmodwarf")
from sd_lib import pix2world, SPX
from scipy.spatial import cKDTree
OUT = "work/muse_cosmodwarf"
RA0, DEC0 = 150.25, 2.27
def std_coords(ra, dec):
    r = np.radians(ra); d = np.radians(dec); r0 = np.radians(RA0); d0 = np.radians(DEC0)
    den = np.sin(d) * np.sin(d0) + np.cos(d) * np.cos(d0) * np.cos(r - r0)
    xi = np.cos(d) * np.sin(r - r0) / den
    eta = (np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(r - r0)) / den
    return np.degrees(xi) * 3600, np.degrees(eta) * 3600
cells = pd.read_csv(f"{OUT}/results/cells.csv", dtype={"cell": str})
ok = cells[cells.status == "ok"]
GS = 2.75
centres = []
for cell in ok.cell:
    z = np.load(f"{OUT}/binned/1049_f158_{cell}.npz")
    if "ra_c" in z:
        centres.append((float(z["ra_c"]), float(z["dec_c"])))
    else:
        W = tuple(z["W"]); ra, dec = pix2world([2499.5], [2499.5], W)
        centres.append((float(ra[0]), float(dec[0])))
    del z
cx, cy = std_coords(np.array([c[0] for c in centres]), np.array([c[1] for c in centres]))
half = 300.0
xmin, xmax = cx.min() - half, cx.max() + half
ymin, ymax = cy.min() - half, cy.max() + half
nx = int(np.ceil((xmax - xmin) / GS)) + 1; ny = int(np.ceil((ymax - ymin) / GS)) + 1
print(f"grid {nx} x {ny} cell {GS}arcsec", flush=True)
grid_all = np.zeros((ny, nx), bool)
for i, cell in enumerate(ok.cell):
    z = np.load(f"{OUT}/binned/1049_f158_{cell}.npz")
    w, fin, W = z["w"], z["fin"], tuple(z["W"])
    valid = (w >= 0.3) & (fin > 0.5)
    yy, xx = np.where(valid)
    if len(xx) == 0:
        del z; continue
    ra, dec = pix2world(xx * 10 + 4.5, yy * 10 + 4.5, W)
    xi, eta = std_coords(ra.ravel(), dec.ravel())
    ix = ((xi - xmin) / GS).astype(int); iy = ((eta - ymin) / GS).astype(int)
    m = (ix >= 0) & (ix < nx) & (iy < ny) & (ix >= 0) & (iy >= 0)
    grid_all[iy[m], ix[m]] = True
    del z, w, fin
    if i % 100 == 0:
        print(i, cell, flush=True)
cell_area = (GS / 3600) ** 2
area_all = float(grid_all.sum() * cell_area)
print(f"unique area (approx, tangent-plane grid {GS}arcsec): pooled={area_all:.4f} deg2")
def unit(ra, dec):
    r = np.radians(np.asarray(ra, float)); d = np.radians(np.asarray(dec, float))
    return np.c_[np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)]
surv = pd.read_csv(f"{OUT}/results/survivors.csv", dtype={"cell": str})
order = np.argsort(-surv.sn_dedup.values)
pts = unit(surv.ra.values, surv.dec.values)
tree = cKDTree(pts)
chord10 = 2 * np.sin(np.radians(10 / 3600) / 2)
kept = np.zeros(len(surv), bool); taken = np.zeros(len(surv), bool)
for idx in order:
    if taken[idx]:
        continue
    kept[idx] = True
    for j in tree.query_ball_point(pts[idx], chord10):
        if j != idx:
            taken[j] = True
print(f"survivors {len(surv)} sky-deduped(10arcsec) unique {int(kept.sum())}")
surv["sky_unique_kept"] = kept
surv.to_csv(f"{OUT}/results/survivors_skychecked.csv", index=False)
lines = [f"unique_area_pooled_deg2_approx={area_all:.4f}",
         f"percell_area_sum_pooled_deg2={float(ok.valid_area_deg2.sum()):.4f}",
         f"survivors={len(surv)} sky_unique_10as={int(kept.sum())}",
         "Method: valid superpixels (w>=0.3, fin>0.5) rasterised at 2.75arcsec on tangent plane about (150.25,2.27); area approx. Sky dedupe greedy by S/N desc within 10arcsec chord."]
open(f"{OUT}/results/unique_sky.txt", "w").write("\n".join(lines))
print("\n".join(lines))
