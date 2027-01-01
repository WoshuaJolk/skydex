import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import sys, time
import numpy as np, pandas as pd
sys.path.insert(0, "./code/muse_gaiadr4brightflux")
from calio import read_cal
from est import measure_stamp, C

ROOT = "."
W = f"{ROOT}/work/muse_gaiadr4brightflux"
bright = pd.read_csv(f"{W}/targets_bright.csv")
cstamp = pd.read_csv(f"{W}/controls_stamp.csv")
targets = pd.concat([bright, cstamp], ignore_index=True)
targets["tid"] = np.arange(len(targets))
print("targets", len(targets), "bright", len(bright), "controls", len(cstamp), flush=True)

cat_cache = {}
def neighbours(prog, exp, filt, det):
    key = (prog, exp, filt, det)
    if key not in cat_cache:
        cat = pd.read_parquet(f"{ROOT}/work/transients/cat/{prog}/{exp}_{filt}.parquet")
        c = cat[cat.det.astype(int) == int(det)]
        cat_cache[key] = (c.x_psf.to_numpy(float), c.y_psf.to_numpy(float))
    return cat_cache[key]

def build_mask(cx, cy, nx, ny, skip_idx):
    mask = np.zeros((401, 401), bool)
    sel = np.where((np.abs(nx - cx) <= C + 5) & (np.abs(ny - cy) <= C + 5))[0]
    for i in sel:
        if i == skip_idx:
            continue
        dx = int(round(nx[i] - cx)); dy = int(round(ny[i] - cy))
        if abs(dx) < 9 and abs(dy) < 9:
            continue
        y0, y1 = max(0, C + dy - 4), min(401, C + dy + 5)
        x0, x1 = max(0, C + dx - 4), min(401, C + dx + 5)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        mask[y0:y1, x0:x1] |= (xx - (C + dx)) ** 2 + (yy - (C + dy)) ** 2 <= 16
    mask[C - 8:C + 9, C - 8:C + 9] = False
    return mask

done_path = f"{W}/measure_done.txt"
done = set()
if os.path.exists(done_path):
    done = set(open(done_path).read().split())
out_path = f"{W}/measurements.csv"
first = not os.path.exists(out_path)
fout = open(out_path, "a")

groups = {}
for _, r in targets.iterrows():
    gk = (int(r.prog), str(r.exp), str(r.filt), int(r.det))
    groups.setdefault(gk, []).append(r)

example_stamps = {}
keys = sorted([k for k in groups if "|".join(map(str, k)) not in done])
print("groups todo", len(keys), "of", len(groups), flush=True)
for ik, (prog, exp, filt, det) in enumerate(keys):
    t0 = time.time()
    lkey = "roman/public/%s/L2/%s_wfi%02d_%s_cal.asdf" % (prog, exp, det, filt)
    try:
        arr, meta = read_cal(lkey, names=("data", "dq"), nchunk=3)
    except Exception as e:
        print("FAILED", lkey, repr(e)[:160], flush=True)
        continue
    img = arr["data"].astype(float) * meta["njy_per_pix"]
    fin = np.isfinite(img)
    sky = float(np.nanmedian(img[fin]))
    sig = float(1.4826 * np.nanmedian(np.abs(img[fin] - sky)))
    nx, ny = neighbours(prog, exp, filt, det)
    rows = []
    for r in groups[(prog, exp, filt, det)]:
        cx, cy = int(round(r.x_psf)), int(round(r.y_psf))
        stamp = img[cy - C:cy + C + 1, cx - C:cx + C + 1] - sky
        if stamp.shape != (401, 401):
            continue
        skip = int(np.argmin((nx - r.x_psf) ** 2 + (ny - r.y_psf) ** 2))
        mask = build_mask(cx, cy, nx, ny, skip)
        m = measure_stamp(stamp, mask)
        # shifted control stamp (+41,+41) if it fits
        fshift = np.nan
        sx, sy = cx + 41, cy + 41
        if sx + C < img.shape[1] and sy + C < img.shape[0] and sx - C >= 0 and sy - C >= 0:
            sstamp = img[sy - C:sy + C + 1, sx - C:sx + C + 1] - sky
            smask = build_mask(sx, sy, nx, ny, -1)
            fshift = measure_stamp(sstamp, smask)["F40"]
        row = dict(tid=int(r.tid), kind=r.kind, prog=prog, exp=exp, filt=filt, det=det,
                   source_id=int(r.source_id), G=float(r.G), bp_rp=float(r.bp_rp), sep=float(r.sep_arcsec),
                   x_psf=float(r.x_psf), y_psf=float(r.y_psf), psf_flux=float(r.psf_flux),
                   kron_flux=float(r.kron_flux), image_flags=int(r.image_flags),
                   nn_distance=float(r.nn_distance), sky_njy=sky, sigma_pix_njy=sig,
                   F_shift40=float(fshift))
        row.update(m)
        rows.append(row)
        if r.kind == "bright" and filt not in example_stamps:
            example_stamps[filt] = stamp.astype(np.float32)
        elif r.kind == "bright":
            ex = example_stamps[filt]
            if ex.shape == stamp.shape and float(r.G) < 9.0 and len(example_stamps) < 40:
                example_stamps.setdefault(f"{filt}_b", []).append(stamp.astype(np.float32))
    if rows:
        df = pd.DataFrame(rows)
        df.to_csv(fout, index=False, header=first)
        first = False
        fout.flush()
    with open(done_path, "a") as f:
        f.write("|".join(map(str, (prog, exp, filt, det))) + "\n")
    print("%d/%d %s %s wfi%02d n=%d %.1fs load=%s" % (ik + 1, len(keys), exp, filt, det,
          len(rows), time.time() - t0, open("/proc/loadavg").read().split()[0]), flush=True)
fout.close()
np.savez_compressed(f"{W}/example_stamps.npz", **{k: v for k, v in example_stamps.items() if isinstance(v, np.ndarray)})
print("done")
