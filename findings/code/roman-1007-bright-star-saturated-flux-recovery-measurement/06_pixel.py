import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Pixel vet (RULES sec. Pixel vet): capped at 6 FLUX-LOSS-OUTLIER
star-filters ranked resid_psf descending, tie-break G ascending.
For one detection each: range-request L2 cal cutout (calcut pattern,
copied from muse_1026brightflux), aperture growth, DQ SATURATED counts
in the 3x3 and 7x7 core. PASS-SATURATED-CORE = >=1 DQ-SATURATED pixel
in the 3x3 core. Stamps saved (small npz) for the figure; every stamp
is viewed by the agent in the figure step. Pixel verdicts do not move
rows in/out of the outlier table."""
import sys, json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
sys.path.insert(0, "code/muse_1007brightflux")
import calcut
from growthlib import growth_curve, dq_counts

W = "work/muse_1007brightflux"
RADII = [2, 4, 7.33, 12, 20, 30, 45, 65, 85]
M = pd.read_parquet(f"{W}/matches.parquet")
O = pd.read_csv(f"{W}/outlier_table.csv", dtype={"source_id": np.int64})
loss = O[O.category == "FLUX-LOSS-OUTLIER"].sort_values(["resid_psf", "gaia_g"], ascending=[False, True]).head(6)
print("capped FLUX-LOSS rows:", len(loss), flush=True)

rows = []; stamps = []
for _, r in loss.iterrows():
    det_rows = M[(M.source_id == r.source_id) & (M.filt == r.filt)].sort_values("sep_arcsec")
    if len(det_rows) == 0:
        rows.append(dict(source_id=int(r.source_id), filt=r.filt, status="NO_MATCH_ROW")); continue
    d = det_rows.iloc[0]
    key = f"roman/public/1007/L2/{d.exp}_wfi{int(d.det):02d}_{r.filt}_cal.asdf"
    try:
        cu = calcut.fetch_cutout(None, None, float(d.x_psf), float(d.y_psf), half=90, key=key)
    except Exception as e:
        rows.append(dict(source_id=int(r.source_id), filt=r.filt, exp=d.exp, det=int(d.det),
                         status=f"FETCH_FAILED {repr(e)[:150]}")); print("FAIL", r.source_id, repr(e)[:150], flush=True); continue
    data = cu["data"].astype(float) * cu["njy_per_dn"]; dq = cu["dq"]
    px, py = float(d.x_psf) - cu["x0"], float(d.y_psf) - cu["y0"]
    bkg, fluxes, valid = growth_curve(data, px, py, RADII, 70, 85)
    sat3, _ = dq_counts(dq, px, py, 1.5); sat7, _ = dq_counts(dq, px, py, 3.5)
    sat08, dnu08 = dq_counts(dq, px, py, 7.33)
    yy, xx = np.mgrid[0:data.shape[0], 0:data.shape[1]]
    core = data[np.hypot(xx - px, yy - py) <= 20]
    peak = float(np.nanmax(core)) if np.isfinite(core).any() else np.nan
    f30 = fluxes.get(30.0, np.nan); f12 = fluxes.get(12.0, np.nan); f65 = fluxes.get(65.0, np.nan)
    verdict = "PASS-SATURATED-CORE" if sat3 >= 1 else "FAIL-NO-SATURATED-CORE"
    rows.append(dict(source_id=int(r.source_id), filt=r.filt, gaia_g=float(r.gaia_g), resid_psf=float(r.resid_psf),
                     exp=d.exp, det=int(d.det), x_psf=float(d.x_psf), y_psf=float(d.y_psf),
                     sat_3x3=sat3, sat_7x7=sat7, sat_r08=sat08, dnu_r08=dnu08,
                     peak20_njy=peak, F30_njy=f30, F65_F12=float(f65 / f12) if f12 else np.nan,
                     bkg_njy=float(bkg), verdict=verdict, status="OK"))
    stamps.append(dict(source_id=int(r.source_id), filt=r.filt, gaia_g=float(r.gaia_g), resid=float(r.resid_psf),
                       data=np.log10(np.clip(data - bkg, 1, None)).astype(np.float32),
                       satmask=((dq & 2) > 0).astype(np.uint8), verdict=verdict))
    print(int(r.source_id), r.filt, verdict, "sat3", sat3, flush=True)

pd.DataFrame(rows).to_csv(f"{W}/pixel_vet.csv", index=False)
np.savez_compressed(f"{W}/pixel_stamps.npz", stamps=np.array(stamps, dtype=object))
print("done", len(rows))
