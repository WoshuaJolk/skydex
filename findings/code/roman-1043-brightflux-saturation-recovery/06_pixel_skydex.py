import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Pixel vet (cap 6 FLUX-LOSS star-filters) + Skydex dedup cones for bright stars.
For each capped row: pick its highest-S/N matched detection, fetch that detector's
L2 _cal.asdf (deleted after use), 61x61 stamp at catalogue (x_psf,y_psf),
DQ SATURATED (bit 2) counts in 3x3/7x7, peak value. Stamp saved as small npz + PNG sheet data.
Skydex: code/skydex/match.py cone 10 arcsec per bright star (subprocess, read-only).
Outputs: pixel_vet.csv, skydex_checks.csv, stamps.npz"""
import sys, os as _os, glob, warnings, subprocess, time
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests
import asdf

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])
def gate(tag):
    L = load1()
    if L >= 48: print(f"LOAD {L:.1f} >=48 abort {tag}", flush=True); sys.exit(3)
    while L >= 40:
        print(f"load {L:.1f} >=40 waiting ({tag})", flush=True); time.sleep(15); L = load1()
        if L >= 48: sys.exit(3)

W = "work/muse_1043brightflux"
B = "https://stpubdata.s3.amazonaws.com/"
UA = {"User-Agent": "brightflux1043/1.0"}
out_csv = f"{W}/outlier_table.csv"
M = pd.read_parquet(f"{W}/matches.parquet")
rows = []
stamps = {}
if _os.path.exists(out_csv):
    O = pd.read_csv(out_csv)
    loss = O[O.category == "FLUX-LOSS-OUTLIER"].sort_values(["resid_psf", "gaia_g"], ascending=[False, True]).head(6)
else:
    loss = pd.DataFrame()
for r in loss.itertuples():
    sub = M[(M.source_id == r.source_id) & (M.filt == r.filt)].sort_values("snr", ascending=False)
    if len(sub) == 0: continue
    d0 = sub.iloc[0]
    gate("L2 fetch")
    key = f"roman/public/1043/L2/{d0.exp}_wfi{int(d0.det):02d}_{r.filt}_cal.asdf"
    dest = f"{W}/cache/rawtmp/cal.asdf"
    rec = dict(source_id=int(r.source_id), filt=r.filt, gaia_g=float(r.gaia_g), resid_psf=float(r.resid_psf),
               exp=d0.exp, det=int(d0.det), key=key, status="")
    try:
        with requests.get(B + key, headers=UA, timeout=600, stream=True) as resp:
            resp.raise_for_status()
            with open(dest, "wb") as f:
                for ch in resp.iter_content(1 << 20): f.write(ch)
        with asdf.open(dest) as af:
            # L2 cal tree: roman.data / roman.dq (tagged dict; no top-level 'cal' key here)
            node = af.tree.get("roman", af.tree)
            def find_arr(names):
                for nm in names:
                    if nm in node: return node[nm]
                for k, v in node.items():
                    if isinstance(v, dict):
                        for nm in names:
                            if nm in v: return v[nm]
                raise KeyError(names)
            cal = find_arr(["data", "cal"]); dq = find_arr(["dq", "pixeldq", "data_quality"])
            x = int(round(float(d0.x_psf))); y = int(round(float(d0.y_psf)))
            H = 30
            cal = np.asarray(cal); dq = np.asarray(dq)
            if cal.ndim == 3: cal = np.nanmax(cal, axis=0) if cal.shape[0] > 1 else cal[0]
            if dq.ndim == 3: dq = np.nanmax(dq, axis=0) if dq.shape[0] > 1 else dq[0]
            stamp = cal[max(0, y - H):y + H + 1, max(0, x - H):x + H + 1]
            dstamp = dq[max(0, y - H):y + H + 1, max(0, x - H):x + H + 1]
            data2, dq2 = stamp, dstamp
            cy, cx = data2.shape[0] // 2, data2.shape[1] // 2
            core3 = dq2[cy - 1:cy + 2, cx - 1:cx + 2]; core7 = dq2[cy - 3:cy + 4, cx - 3:cx + 4]
            rec.update(nsats3=int(((core3 & 2) > 0).sum()), nsats7=int(((core7 & 2) > 0).sum()),
                       peak=float(np.nanmax(data2[cy - 3:cy + 4, cx - 3:cx + 4])),
                       verdict="PASS-SATURATED-CORE" if ((core3 & 2) > 0).any() else "FAIL-NO-SATURATED-CORE")
            stamps[f"{int(r.source_id)}_{r.filt}"] = (data2.astype(np.float32), dq2.astype(np.int32))
    except Exception as e:
        rec.update(verdict=f"NOT-FETCHED ({repr(e)[:120]})")
    finally:
        if _os.path.exists(dest): _os.remove(dest)
    rows.append(rec); print(rec, flush=True)
pd.DataFrame(rows).to_csv(f"{W}/pixel_vet.csv", index=False)
if stamps: np.savez_compressed(f"{W}/stamps.npz", **{k: v[0] for k, v in stamps.items()}, **{k + "__dq": v[1] for k, v in stamps.items()})

# Skydex dedup: bright star positions (skip if already done: pixel refetch reruns)
if _os.path.exists(f"{W}/skydex_checks.csv") and len(pd.read_csv(f"{W}/skydex_checks.csv")) >= 451:
    print("skydex_checks.csv already complete, skipping cones"); sys.exit(0)
G = pd.read_csv(f"{W}/gaia_box.csv")
bright = G[G.phot_g_mean_mag < 13]
srows = []
for r in bright.itertuples():
    try:
        cp = subprocess.run([sys.executable, "code/skydex/match.py", f"{r.ra_p:.6f}", f"{r.dec_p:.6f}", "10"],
                            capture_output=True, text=True, timeout=120)
        txt = (cp.stdout + cp.stderr).strip().replace("\n", " ")[:400]
    except Exception as e:
        txt = f"NOT CHECKED ({repr(e)[:120]})"
    srows.append(dict(source_id=int(r.source_id), gaia_g=float(r.phot_g_mean_mag), ra=float(r.ra_p), dec=float(r.dec_p), skydex=txt))
    print(srows[-1], flush=True)
pd.DataFrame(srows).to_csv(f"{W}/skydex_checks.csv", index=False)
try:
    cp = subprocess.run([sys.executable, "code/skydex/match.py", "--program", "1043"], capture_output=True, text=True, timeout=120)
    open(f"{W}/skydex_program1043.txt", "w").write(cp.stdout + cp.stderr)
except Exception as e:
    open(f"{W}/skydex_program1043.txt", "w").write(f"NOT CHECKED {e!r}")
print("done")
