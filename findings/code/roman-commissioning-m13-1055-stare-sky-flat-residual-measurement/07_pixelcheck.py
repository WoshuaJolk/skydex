"""muse_m13skyflat 07_pixelcheck: independent pixel-level verification of
primary REPRODUCIBLE-PATTERN finalists (RULES.md, frozen cap 6 by
A8/median(A8_sh)). Re-reads L2 frames; 256-px blocks, 3-pass 4-sigma
clipped MEAN on catalogue-masked usable pixels (Amendment A1 mask),
plane-subtracted fractional, arcmin-binned (2x2 median). PASS per
finalist iff corr vs frozen grand arcmin map >= 0.5 over common bins.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, io, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "code/muse_m13skyflat")
import numpy as np, pandas as pd, requests, pyarrow.parquet as pq
import importlib.util
spec = importlib.util.spec_from_file_location("m02", "code/muse_m13skyflat/02_measure.py")
m02 = importlib.util.module_from_spec(spec); spec.loader.exec_module(m02)
import l3io

W = "work/muse_m13skyflat"
BUCKET = "https://stpubdata.s3.amazonaws.com/"
_s = requests.Session(); _s.headers["User-Agent"] = "python-requests"
EDGES256 = list(range(0, 4088, 256)) + [4088]
UC = (np.array([e + 128.0 for e in EDGES256[:-1]]) - 2043.5) / 2043.5
Ug16, Vg16 = np.meshgrid(UC, UC)


def clipped_mean_block(vals):
    v = vals
    for _ in range(3):
        if len(v) < 10:
            break
        med = float(np.median(v))
        mad = float(np.median(np.abs(v - med)))
        sig = 1.4826 * mad
        if sig <= 0 or not np.isfinite(sig):
            break
        keep = np.abs(v - med) <= 4 * sig
        if keep.sum() == len(v) or keep.sum() < 10:
            v = v[keep] if keep.sum() >= 10 else v
            break
        v = v[keep]
    return float(np.mean(v)) if len(v) else np.nan


def verify_map(exp, det, filt):
    fl = filt.lower()
    key = f"roman/public/1055/L2/{exp}_{det}_{fl}_cal.asdf"
    hdr = l3io.header(key)
    data = l3io.read_array(key, "data", hdr=hdr).astype(np.float32)
    dq = l3io.read_array(key, "dq", hdr=hdr)
    try:
        dq2 = l3io.read_array(key, "dq2", hdr=hdr)
    except Exception:
        dq2 = np.zeros_like(dq)
    ckey = f"roman/public/1055/L4/{exp}_{det}_{fl}_cat.parquet"
    resp = _s.get(BUCKET + ckey, timeout=300); resp.raise_for_status()
    cat = pq.read_table(io.BytesIO(resp.content))
    mask = m02.catalogue_mask(data.shape, cat, bright=False)
    del cat
    usable = np.isfinite(data) & (dq == 0) & (dq2 == 0) & (~mask)
    del dq, dq2, mask
    G16 = np.full((16, 16), np.nan)
    for iy in range(16):
        for ix in range(16):
            ys, ye = EDGES256[iy], EDGES256[iy + 1]
            xs, xe = EDGES256[ix], EDGES256[ix + 1]
            u = usable[ys:ye, xs:xe]
            cnt = int(u.sum())
            if cnt >= 2000 and cnt >= 0.25 * u.size:
                G16[iy, ix] = clipped_mean_block(data[ys:ye, xs:xe][u].astype(np.float64))
    del data, usable
    ys, xs = np.where(np.isfinite(G16))
    if len(ys) < 50:
        return np.full((8, 8), np.nan)
    A = np.column_stack([np.ones(len(ys)), Ug16[ys, xs], Vg16[ys, xs]])
    coef, *_ = np.linalg.lstsq(A, G16[ys, xs], rcond=None)
    a, bx, by = [float(c) for c in coef]
    f16 = (G16 - (a + bx * Ug16 + by * Vg16)) / a
    out = np.full((8, 8), np.nan)
    for I in range(8):
        for J in range(8):
            sub = f16[2 * I:2 * I + 2, 2 * J:2 * J + 2]
            if int(np.isfinite(sub).sum()) >= 2:
                out[I, J] = float(np.nanmedian(sub))
    return out


def pear(a, b):
    m = np.isfinite(a) & np.isfinite(b)
    if m.sum() < 8:
        return np.nan, int(m.sum())
    return float(np.corrcoef(a[m], b[m])[0, 1]), int(m.sum())


def main():
    R = pd.read_csv(f"{W}/maps_summary.csv")
    fin = R[R["verdict_primary"] == "REPRODUCIBLE-PATTERN"].copy()
    store = np.load(f"{W}/maps_store.npz")
    f = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str})
    f = f[(f["status"] == "OK")].copy()
    f["badq_s"] = f["badq"].fillna("").astype(str).str.strip()
    f = f[f["badq_s"] != "BADQ"].drop_duplicates(subset=["exp", "det", "filt"], keep="last")
    lines = []
    if len(fin) == 0:
        lines.append("no primary REPRODUCIBLE-PATTERN finalists; pixelcheck not triggered")
        open(f"{W}/pixelcheck_report.txt", "w").write("\n".join(lines) + "\n")
        print(lines[0]); return
    fin["ratio"] = fin["A8_1e3"] / fin["A8_sh_med_1e3"]
    fin = fin.sort_values("ratio", ascending=False).head(6)
    lines.append(f"finalists verified: {len(fin)} (frozen cap 6)")
    for r in fin.itertuples():
        g = f[(f["filt"] == r.filt) & (f["det"] == r.det)].sort_values(["date", "start", "exp"])
        maps = []
        for e in g.itertuples():
            try:
                maps.append(verify_map(str(e.exp), str(r.det), str(r.filt)))
            except Exception as ex:
                print("verify frame failed", r.filt, r.det, e.exp, type(ex).__name__, str(ex)[:120], flush=True)
        if not maps:
            lines.append(f"{r.filt} {r.det}: NO FRAMES VERIFIED")
            continue
        with np.errstate(invalid="ignore"):
            vm = np.nanmean(np.stack(maps), axis=0)
        frozen = store[f"{r.filt}_{r.det}_grand"]
        c, nb = pear(vm, frozen)
        lines.append(f"{r.filt} {r.det}: corr={c:.4f} over {nb} bins, frames={len(maps)} PASS={bool(np.isfinite(c) and c >= 0.5)}")
    txt = "\n".join(lines)
    open(f"{W}/pixelcheck_report.txt", "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
