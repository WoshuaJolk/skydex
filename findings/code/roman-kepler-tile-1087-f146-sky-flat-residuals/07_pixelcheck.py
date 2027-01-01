"""muse_kepskyflat 07_pixelcheck: finalist pixel-level verification (RULES Amendment V1).

For each REPRODUCIBLE-PATTERN (prog,filt,det): re-range-read its L2 frames,
compute an INDEPENDENT map (256-px blocks, per-block 3-pass 4-sigma-clipped
MEAN, same frozen catalogue mask and 2x5-sigma pixel clip, own plane fit,
fractional, 2x2-arcmin-binned) and correlate with the frozen mean arcmin
map. PASS iff corr >= 0.5 over common valid bins (threshold set in
Amendment V1 BEFORE this ran). Range reads only; nothing retained.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, io
sys.path.insert(0, "code/muse_kepskyflat")
import numpy as np, pandas as pd, requests, pyarrow.parquet as pq
import l3io
import importlib.util
spec = importlib.util.spec_from_file_location("m02", "code/muse_kepskyflat/02_measure.py")
m02 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m02)

W = "work/muse_kepskyflat"
BUCKET = "https://stpubdata.s3.amazonaws.com/"
_s = requests.Session()
_s.headers["User-Agent"] = "python-requests"
EDGES256 = list(range(0, 4088, 256)) + [4088]
U16 = (np.arange(16) * 256.0 + 128.0 - 2043.5) / 2043.5
Ug16, Vg16 = np.meshgrid(U16, U16)


def clipped_mean(vals, passes=3, nsig=4.0):
    v = vals[np.isfinite(vals)]
    if len(v) < 100:
        return np.nan
    for _ in range(passes):
        mu, sd = float(np.mean(v)), float(np.std(v))
        if sd <= 0:
            break
        v2 = v[np.abs(v - mu) <= nsig * sd]
        if len(v2) < 100:
            break
        v = v2
    return float(np.mean(v))


def grid256(data, usable):
    G = np.full((16, 16), np.nan)
    for iy in range(16):
        for ix in range(16):
            ys, ye = EDGES256[iy], EDGES256[iy + 1]
            xs, xe = EDGES256[ix], EDGES256[ix + 1]
            u = usable[ys:ye, xs:xe]
            if int(u.sum()) >= 0.2 * u.size:
                G[iy, ix] = clipped_mean(data[ys:ye, xs:xe][u])
    return G


def plane16(G):
    ys, xs = np.where(np.isfinite(G))
    if len(ys) < 20:
        return np.nan, np.nan, np.nan
    A = np.column_stack([np.ones_like(ys), Ug16[ys, xs], Vg16[ys, xs]])
    coef, *_ = np.linalg.lstsq(A, G[ys, xs], rcond=None)
    return float(coef[0]), float(coef[1]), float(coef[2])


def arcmin8(f16):
    out = np.full((8, 8), np.nan)
    for I in range(8):
        for J in range(8):
            sub = f16[2 * I:2 * I + 2, 2 * J:2 * J + 2]
            if int(np.isfinite(sub).sum()) >= 2:
                out[I, J] = float(np.nanmean(sub))
    return out


def pear(a, b):
    m = np.isfinite(a) & np.isfinite(b)
    if m.sum() < 8:
        return np.nan
    return float(np.corrcoef(a[m], b[m])[0, 1])


def main():
    M = pd.read_csv(f"{W}/maps_summary.csv")
    rep = M[M.verdict == "REPRODUCIBLE-PATTERN"]
    f = pd.read_csv(f"{W}/frames_new.csv", dtype={"exp": str})
    f["prog"] = f["prog"].astype(int)
    Z = np.load(f"{W}/maps_store.npz")
    rows = []
    for r in rep.itertuples():
        sel = f[(f.prog == 1087) & (f.filt == r.filt) & (f.det == r.det) &
                (f.status == "OK")].sort_values("date")
        maps = []
        for rr in sel.itertuples():
            if isinstance(rr.badq, str) and rr.badq.strip() == "BADQ":
                continue
            prog, filt, det, exp = 1087, rr.filt, rr.det, rr.exp
            fl = filt.lower()
            key = f"roman/public/{prog}/L2/{exp}_{det}_{fl}_cal.asdf"
            hdr = l3io.header(key)
            data = l3io.read_array(key, "data", hdr=hdr).astype(np.float32)
            dq = l3io.read_array(key, "dq", hdr=hdr)
            try:
                dq2 = l3io.read_array(key, "dq2", hdr=hdr)
            except Exception:
                dq2 = np.zeros_like(dq)
            for _try in range(6):
                try:
                    resp = _s.get(BUCKET + f"roman/public/{prog}/L4/{exp}_{det}_{fl}_cat.parquet", timeout=180)
                    resp.raise_for_status()
                    break
                except Exception:
                    if _try == 5: raise
                    import time as _time; _time.sleep(2+3*_try)
            cat = pq.read_table(io.BytesIO(resp.content))
            base = np.isfinite(data) & (dq == 0) & (dq2 == 0)
            cmask = m02.catalogue_mask(data.shape, cat, bright=False)
            usable = m02.clipped(data, base & (~cmask))
            G = grid256(data.astype(np.float64), usable)
            del data, dq, dq2, cat, cmask, usable
            a, bx, by = plane16(G)
            if not np.isfinite(a) or a == 0:
                continue
            f16 = (G - (a + bx * Ug16 + by * Vg16)) / a
            maps.append(arcmin8(f16))
        if not maps:
            rows.append(dict(prog=1087, filt=r.filt, det=r.det, n_frames=0,
                             corr_pixel=np.nan, status="NOT-VERIFIED-no-frames"))
            continue
        A = np.stack(maps)
        valid = np.mean(np.isfinite(A), axis=0) >= 0.80
        mv = np.nanmean(A, axis=0); mv[~valid] = np.nan
        frozen = Z[f"{r.filt}_{r.det}"]
        c = pear(mv, frozen)
        ok = np.isfinite(c) and c >= 0.5
        rows.append(dict(prog=1087, filt=r.filt, det=r.det, n_frames=len(maps),
                         n_valid_bins=int(valid.sum()), corr_pixel=c,
                         status=("PASS" if ok else "FAIL")))
    out = pd.DataFrame(rows)
    out.to_csv(f"{W}/pixelcheck.csv", index=False)
    txt = out.to_string(index=False)
    open(f"{W}/pixelcheck_report.txt", "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
