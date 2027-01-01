import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Pixel stamps for capped amended finalists: best-S/N detection in the
min-colour epoch and in the max-colour epoch, in EACH filter (<=4 stamps per
finalist). Streams each L2 _cal.asdf into memory (never written), cuts
61x61 stamps. No verdict here (I inspect the contact sheet myself)."""
import sys, io, warnings
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests, asdf
from s3util import B

W = "work/muse_1043colvar213"
os.makedirs(f"{W}/stamps", exist_ok=True)
try:
    fin = pd.read_csv(f"{W}/finalists_amended.csv")
    cap = fin[fin.pixel_cap].copy()
except Exception:
    cap = pd.DataFrame()
cl = pd.read_parquet(f"{W}/clusters.parquet")
UA = {"User-Agent": "colvar213/1.0"}
rows = []
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])
print("load", load1(), "capped", len(cap), flush=True)
for r in cap.itertuples():
    sub = cl[cl.sid == int(r.sid)].copy()
    sub["snr"] = sub.psf_flux / sub.psf_flux_err
    picks = []
    for tag, dt in (("minC", str(r.date_minC)), ("maxC", str(r.date_maxC))):
        for filt in ("f158", "f213"):
            s = sub[(sub.date == dt) & (sub.filt == filt)]
            if len(s): picks.append((f"{tag}", s.sort_values("snr", ascending=False).iloc[0]))
    seen = set()
    for tag, b in picks:
        key = (str(b.exp), int(b.det))
        if key in seen: continue
        seen.add(key)
        L = load1()
        if L >= 48: print("LOAD>=48 abort before stamp", key, flush=True); sys.exit(3)
        exp = str(b.exp); det = int(b.det); filt = str(b.filt)
        name = f"{exp}_wfi{det:02d}_{filt}"
        x0, y0 = int(round(float(b.x_psf))), int(round(float(b.y_psf)))
        buf = None
        for attempt in range(3):
            try:
                rq = requests.get(B + f"roman/public/1043/L2/{name}_cal.asdf", headers=UA, timeout=600)
                rq.raise_for_status(); buf = io.BytesIO(rq.content); del rq; break
            except Exception as e:
                print("fetch fail", name, e, flush=True); buf = None
        if buf is None: continue
        with asdf.open(buf) as af:
            R = af["roman"]; m = R["meta"]
            scale = float(m["photometry"]["conversion_megajanskys"]) * float(m["photometry"]["pixel_area"]) * 1e15
            img = np.asarray(R["data"], dtype=np.float64) * scale
            dq = np.asarray(R["dq"]); er = np.asarray(R["err"], dtype=np.float32) * scale
        img[(dq & 1) > 0] = np.nan
        H = 30
        stamp = np.full((61, 61), np.nan); estamp = np.full((61, 61), np.nan)
        ya, yb = max(y0 - H, 0), min(y0 + H + 1, img.shape[0]); xa, xb = max(x0 - H, 0), min(x0 + H + 1, img.shape[1])
        stamp[ya-(y0-H):yb-(y0-H), xa-(x0-H):xb-(x0-H)] = img[ya:yb, xa:xb]
        estamp[ya-(y0-H):yb-(y0-H), xa-(x0-H):xb-(x0-H)] = er[ya:yb, xa:xb]
        fn = f"{W}/stamps/sid{int(r.sid)}_{tag}_{exp}_wfi{det:02d}_{filt}.npz"
        np.savez_compressed(fn, img=stamp.astype(np.float32), err=estamp.astype(np.float32), x=x0, y=y0)
        rows.append(dict(sid=int(r.sid), rank=int(r.rank), tag=tag, epoch_date=str(b.date),
                         exp=exp, det=det, filt=filt,
                         x_psf=float(b.x_psf), y_psf=float(b.y_psf), psf_flux=float(b.psf_flux),
                         snr=float(b.snr), stamp=fn,
                         edge=(x0 < 35 or y0 < 35 or x0 > 4050 or y0 > 4050)))
        print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv(f"{W}/stamp_meta.csv", index=False)
print("stamps", len(rows))
