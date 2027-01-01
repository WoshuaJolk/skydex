import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Latent/persistence catalogue check for capped finalists' stamps
(AGENTS_COMMON 2026-12-12): for each stamp detection, same detector and
pixel (+/-3 px) in preceding exposures within 72 min in the F158/F213
cache (other-filter predecessors NOT in this cache -- recorded limitation);
predecessor with AB < 17.5 flags LATENT-RISK for that stamp."""
import sys, warnings
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd

W = "work/muse_1043colvar213"
sm = pd.read_csv(f"{W}/stamp_meta.csv") if os.path.exists(f"{W}/stamp_meta.csv") else pd.DataFrame()
cl = pd.read_parquet(f"{W}/clusters.parquet", columns=["sid", "date", "filt", "det", "mjd_mid", "x_psf", "y_psf", "psf_flux", "exp"])
ex = pd.read_csv(f"{W}/exposures.csv")
exp_mjd = dict(zip(ex.exp.astype(str), ex.mjd_mid))
rows = []
BRIGHT = 10 ** ((31.4 - 17.5) / 2.5)
for r in sm.itertuples():
    mjd0 = exp_mjd.get(str(r.exp), np.nan)
    det = int(r.det)
    pred = cl[(cl.det == det) & (cl.mjd_mid < mjd0) & (cl.mjd_mid > mjd0 - 0.05)].copy()
    near = pred[(np.abs(pred.x_psf - r.x_psf) <= 3) & (np.abs(pred.y_psf - r.y_psf) <= 3)] if len(pred) else pred
    bright = near[near.psf_flux > BRIGHT] if len(near) else near
    rows.append(dict(sid=int(r.sid), rank=int(r.rank), tag=str(r.tag), filt=str(r.filt), epoch_date=str(r.epoch_date),
                     exp=str(r.exp), det=det, mjd=float(mjd0),
                     n_pred_near3px=int(len(near)), n_pred_bright17p5=int(len(bright)),
                     pred_max_flux=(float(bright.psf_flux.max()) if len(bright) else 0.0),
                     latent_risk=bool(len(bright)),
                     note="predecessors searched only in F158/F213 cache; other-filter predecessors not in cache"))
out = pd.DataFrame(rows)
out.to_csv(f"{W}/latent_check.csv", index=False)
print(out.to_string() if len(out) else "no stamps")
