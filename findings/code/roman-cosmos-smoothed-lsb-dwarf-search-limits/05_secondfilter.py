import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
# Second filter F062 for provisional diffuse survivors (wave-6 06_secondfilter.py
# via muse_smoothpfsc 05, adapted: F062 per frozen muse_cosmodwarf RULES.md).
import sys, numpy as np, pandas as pd
sys.path.insert(0, "code/muse_cosmodwarf")
from sd_lib import key_for, fetch_native, catalogue_mask, bin_native, background, detect, pix2world, SPX, SECOND_FILT
OUT = "work/muse_cosmodwarf"
pix = pd.read_csv(f"{OUT}/results/pixel_classifications.csv", dtype={"prog": str})
sel = pix[(pix.class_op == "D") & (pix.C1_pass == True)].copy()
print("provisional D candidates:", len(sel), flush=True)
foot = pd.read_csv(f"{OUT}/results/footprint.csv", dtype={"cell": str, "f062_visit_chosen": str})
f062visit = dict(zip(foot.cell, foot.f062_visit_chosen))
out = []
_s2 = pd.read_parquet("work/muse_clusters/cat/sample2_1049.parquet", columns=["ra", "dec", "fl158", "m158"])
_mg = pd.read_parquet("work/muse_clusters/cat/merged_1049.parquet", columns=["ra", "dec", "fl158", "m158"])
merged = pd.concat([_s2, _mg[_mg.m158 < 17]], ignore_index=True)
for cell, grp in sel.groupby("cell"):
    visit2 = f062visit.get(cell, "")
    if not visit2 or (isinstance(visit2, float) and np.isnan(visit2)):
        for _, r in grp.iterrows():
            out.append(dict(sid=r.sid, prog="1049", cell=cell, ra=r.ra, dec=r.dec, second_filt=SECOND_FILT,
                            second_visit="", second_sn_max3as=np.nan, second_best_kernel=None, C5_pass=False,
                            C5_note="no F062 coadd for this cell in keys.tsv"))
        print(cell, "no F062 coadd", flush=True); continue
    path = f"{OUT}/binned/1049_{SECOND_FILT}_{cell}.npz"
    if not os.path.exists(path):
        img, W, meta = fetch_native(key_for("1049", visit2, cell, SECOND_FILT))
        ra_c = float(pix2world([2499.5], [2499.5], W)[0][0]); dec_c = float(pix2world([2499.5], [2499.5], W)[1][0])
        mask, rt, nsrc = catalogue_mask(img.shape, W, merged, ra_c, dec_c)
        sb, w, fin = bin_native(img, mask)
        np.savez_compressed(path, sb=sb, w=w, fin=fin, ra_c=ra_c, dec_c=dec_c, W=np.array(W), roundtrip=rt, nsrc=nsrc)
        del img, mask
        print("binned second", SECOND_FILT, visit2, cell, flush=True)
    z = np.load(path); sb, w = z["sb"], z["w"]
    bg, resid, _ = background(sb, w); kernels, peaks = detect(resid, w)
    for _, r in grp.iterrows():
        # survivor superpixel coords in the F158 cell; F062 coadd of the same cell
        # name shares the sky-cell grid (wave-6 precedent) -- x_sp/y_sp used directly.
        xi, yi = int(round(r.x_sp)), int(round(r.y_sp)); rad = int(np.ceil(3.0 / SPX))
        best = 0.0; bestsig = None
        for sig in (1.5, 3.0, 6.0):
            sub = kernels[sig]["sn"][max(0, yi - rad):yi + rad + 1, max(0, xi - rad):xi + rad + 1]
            v = float(sub.max()) if sub.size else 0.0
            if v > best:
                best = v; bestsig = sig
        out.append(dict(sid=r.sid, prog="1049", cell=cell, ra=r.ra, dec=r.dec, second_filt=SECOND_FILT,
                        second_visit=visit2, second_sn_max3as=best, second_best_kernel=bestsig,
                        C5_pass=bool(best >= 3.5), C5_note=""))
        print(r.sid, "second sn", round(best, 2), bestsig, flush=True)
pd.DataFrame(out).to_csv(f"{OUT}/results/second_filter.csv", index=False)
print("done", len(out))
