import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Standalone planted-stamp proof (frozen RULES.md): a real bright-star stamp
from the Sample-A1 F158 predecessor wfi01 image, scaled, added to empty pixels
of the Sample-A1 F062 successor wfi01 image, recovered with the same aperture
code as 03_measure.py."""
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from scipy.spatial import cKDTree
import importlib.util
spec = importlib.util.spec_from_file_location("meas", "the project root/code/muse_1043persistence/03_measure.py")
src = open(spec.origin).read().split("\njobs = {}")[0]
ns = {"__file__": spec.origin, "__name__": "meas_header"}
exec(src, ns)
measure = ns["measure"]; catxy = ns["catxy"]
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"
pred_exp, exp, pfilt, filt, det = "r0104304001001005001_0004", "r0104304002001001001_0001", "f158", "f062", 1

def gate():
    while True:
        L = float(open("/proc/loadavg").read().split()[0])
        if L >= 48.0: print("ABORT load>=48", flush=True); sys.exit(3)
        if L < 40.0: return
        print("GATE WAIT", L, flush=True); time.sleep(15)

gate()
arrp, metap = read_cal(f"roman/public/1043/L2/{pred_exp}_wfi{det:02d}_{pfilt}_cal.asdf", names=("data",), nchunk=3)
pdata = arrp["data"].astype(float) * float(metap["njy_per_pix"]); del arrp
gate()
arr, meta = read_cal(f"roman/public/1043/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf", names=("data", "dq"), nchunk=3)
data = arr["data"].astype(float); dq = arr["dq"]; njy = float(meta["njy_per_pix"])
T = pd.read_csv(W + "targets.csv", dtype={"pair_id": str})
cand = T[(T.pair_id == "A1") & (T.det == det)].sort_values("psf_flux", ascending=False)
stamp = None; base_ap = None
for r in cand.itertuples():
    ix, iy = int(round(r.x)), int(round(r.y))
    st = pdata[iy - 10:iy + 11, ix - 10:ix + 11].copy()
    if st.shape != (21, 21) or not np.isfinite(st).all(): continue
    st = st - np.median(st)
    yy, xx = np.mgrid[iy - 10:iy + 11, ix - 10:ix + 11]; m = np.hypot(xx - r.x, yy - r.y) <= 1.818
    ba = float(np.sum(st[m]))
    if ba > 1000:
        stamp = st; base_ap = ba
        print("stamp source psf_flux", r.psf_flux, "x,y", r.x, r.y, "base_ap_nJy", ba, flush=True); break
assert stamp is not None, "no finite bright stamp found"
cxy = catxy(exp, filt, det); tree = cKDTree(cxy)
rng = np.random.default_rng(11); planted = []; tries = 0
while len(planted) < 12 and tries < 2000:
    tries += 1; px, py = rng.uniform(60, 4028, 2)
    if tree.query([px, py], k=1)[0] < 25: continue
    scale = rng.uniform(0.2, 2.0); inj = data.copy()
    jx, jy = int(round(px)), int(round(py))
    inj[jy - 10:jy + 11, jx - 10:jx + 11] += stamp * scale / njy
    mm = measure(inj, dq, float(px), float(py), njy, tree)
    if not np.isfinite(mm["flux02"]): continue
    planted.append(dict(x=float(px), y=float(py), expected_nJy=float(base_ap * scale),
                        measured_nJy=float(mm["flux02"]), err_nJy=float(mm["err02"])))
pd.DataFrame(planted).to_csv(W + "planted_proof.csv", index=False)
rr = pd.DataFrame(planted)
assert len(rr) >= 8, f"only {len(rr)} planted stamps recovered"
print(rr.assign(ratio=rr.measured_nJy / rr.expected_nJy).round(3).to_string(index=False))
print("median ratio", float(np.median(rr.measured_nJy / rr.expected_nJy)), "n=", len(rr), flush=True)
print("DONE planted", flush=True)
