import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import sys, time
import numpy as np, pandas as pd
sys.path.insert(0, "./code/muse_bulgebrightflux")
from calio import read_cal
from est import measure_stamp, C
from l4io import read_remote_parquet_columns

ROOT = "."
W = f"{ROOT}/work/muse_bulgebrightflux"
bright = pd.read_csv(f"{W}/targets_bright.csv")
cstamp = pd.read_csv(f"{W}/controls_stamp.csv")
targets = pd.concat([bright, cstamp], ignore_index=True)
targets["tid"] = np.arange(len(targets))
print("targets", len(targets), "bright", len(bright), "controls", len(cstamp), flush=True)
# brightest (min G) bright target per filter -> save its stamp for fig_stamps
brightest = {}
for filt, g in targets[targets.kind=="bright"].groupby("filt"):
    r = g.sort_values("G").iloc[0]; brightest[filt] = int(r.tid)

sizes = {}
with open(f"{ROOT}/data/index/keys.tsv") as fh:
    for line in fh:
        if line.startswith("roman/public/1054/L4/") and "_cat.parquet" in line:
            p = line.rstrip("\n").split("\t"); sizes[p[0]] = int(p[2])

cat_cache = {}
def neighbours(exp, filt, det):
    key = (exp, filt, det)
    if key not in cat_cache:
        k = f"roman/public/1054/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
        c, meta, nb = read_remote_parquet_columns(k, sizes[k], ["x_psf", "y_psf"])
        cat_cache[key] = (np.asarray(c["x_psf"], float), np.asarray(c["y_psf"], float))
    return cat_cache[key]

def build_mask(cx, cy, nx, ny, skip_idx):
    mask = np.zeros((401, 401), bool)
    sel = np.where((np.abs(nx - cx) <= C + 5) & (np.abs(ny - cy) <= C + 5))[0]
    for i in sel:
        if i == skip_idx: continue
        dx = int(round(nx[i] - cx)); dy = int(round(ny[i] - cy))
        if abs(dx) < 9 and abs(dy) < 9: continue
        y0, y1 = max(0, C + dy - 4), min(401, C + dy + 5)
        x0, x1 = max(0, C + dx - 4), min(401, C + dx + 5)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        mask[y0:y1, x0:x1] |= (xx - (C + dx)) ** 2 + (yy - (C + dy)) ** 2 <= 16
    mask[C - 8:C + 9, C - 8:C + 9] = False
    return mask

_yy, _xx = np.mgrid[-C:C+1, -C:C+1]
_R2 = _xx**2 + _yy**2
def local_sky(raw, mask):
    sel = np.isfinite(raw) & (~mask) & (_R2 > 50*50)
    return float(np.median(raw[sel])) if sel.any() else float(np.nanmedian(raw[np.isfinite(raw)]))
done_path = f"{W}/measure_done.txt"
done = set(open(done_path).read().split()) if os.path.exists(done_path) else set()
out_path = f"{W}/measurements.csv"
first = not os.path.exists(out_path)
fout = open(out_path, "a")
groups = {}
for _, r in targets.iterrows():
    groups.setdefault((str(r.exp), str(r.filt), int(r.det)), []).append(r)
example_stamps = {}
keys = sorted([k for k in groups if "|".join(map(str, k)) not in done])
print("groups todo", len(keys), "of", len(groups), flush=True)
for ik, (exp, filt, det) in enumerate(keys):
    t0 = time.time()
    lkey = f"roman/public/1054/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf"
    try:
        arr, meta = read_cal(lkey, names=("data", "dq"), nchunk=3)
        nx, ny = neighbours(exp, filt, det)
    except Exception as e:
        print("FAILED", lkey, repr(e)[:160], flush=True); continue
    img = arr["data"].astype(float) * meta["njy_per_pix"]
    fin = np.isfinite(img)
    sky = float(np.nanmedian(img[fin])); sig = float(1.4826 * np.nanmedian(np.abs(img[fin] - sky)))
    rows = []
    for r in groups[(exp, filt, det)]:
        cx, cy = int(round(r.x_psf)), int(round(r.y_psf))
        if cy - C < 0 or cx - C < 0 or cy + C + 1 > img.shape[0] or cx + C + 1 > img.shape[1]: continue
        raw = img[cy - C:cy + C + 1, cx - C:cx + C + 1]
        skip = int(np.argmin((nx - r.x_psf) ** 2 + (ny - r.y_psf) ** 2))
        mask = build_mask(cx, cy, nx, ny, skip)
        sky_local = local_sky(raw, mask)
        stamp = raw - sky_local
        m = measure_stamp(stamp, mask)
        fshift = np.nan
        sx, sy = cx + 41, cy + 41
        if sx + C < img.shape[1] and sy + C < img.shape[0] and sx - C >= 0 and sy - C >= 0:
            sraw = img[sy - C:sy + C + 1, sx - C:sx + C + 1]
            smask = build_mask(sx, sy, nx, ny, -1)
            sstamp = sraw - local_sky(sraw, smask)
            fshift = measure_stamp(sstamp, smask)["F40"]
        row = dict(tid=int(r.tid), kind=r.kind, exp=exp, filt=filt, subfield=int(r.subfield), det=det,
                   source_id=int(r.source_id), ra_gaia=float(r.ra_gaia), dec_gaia=float(r.dec_gaia),
                   G=float(r.G), bp_rp=float(r.bp_rp), sep=float(r.sep_arcsec), tier=str(r.tier), multi_match=bool(r.multi_match),
                   nn_sig_px=float(r.nn_sig_px), nn_sig10_px=float(r.nn_sig10_px), nn_all_arcsec=float(r.nn_distance),
                   nn_sig_fluxratio=float(r.nn_sig_fluxratio), sep2_fluxratio=float(r.sep2_fluxratio) if hasattr(r,"sep2_fluxratio") else np.nan,
                   x_psf=float(r.x_psf), y_psf=float(r.y_psf), psf_flux=float(r.psf_flux), kron_flux=float(r.kron_flux),
                   image_flags=int(r.image_flags), psf_flags=int(r.psf_flags), sharpness=float(r.sharpness),
                   sky_njy=float(sky_local), sky_det_njy=sky, sigma_pix_njy=sig, F_shift40=float(fshift))
        row.update(m); rows.append(row)
        if int(r.tid) in brightest.values():
            example_stamps[filt] = stamp.astype(np.float32)
    if rows:
        pd.DataFrame(rows).to_csv(fout, index=False, header=first); first = False; fout.flush()
    with open(done_path, "a") as f: f.write("|".join(map(str, (exp, filt, det))) + "\n")
    print("%d/%d %s %s wfi%02d n=%d %.1fs load=%s" % (ik+1, len(keys), exp, filt, det, len(rows), time.time()-t0,
          open("/proc/loadavg").read().split()[0]), flush=True)
fout.close()
if example_stamps:
    np.savez_compressed(f"{W}/example_stamps.npz", **example_stamps)
print("done")
