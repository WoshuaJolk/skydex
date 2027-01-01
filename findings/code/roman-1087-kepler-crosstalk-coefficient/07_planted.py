import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import warnings
warnings.filterwarnings("ignore")
import sys, csv
sys.path.insert(0, "code/muse_kepcrosstalk")
import numpy as np
from scipy import ndimage
import xtlib

EXP = xtlib.EXPS[0]


def quiet_positions(sci, err, dq, bg, satdil10, n=240):
    quiet = (dq == 0) & np.isfinite(sci) & np.isfinite(err) & (err > 0) & (~satdil10)
    quiet &= (np.abs(np.asarray(sci, dtype=np.float64) - bg) < 4.0 * np.asarray(err, dtype=np.float64))
    quiet[:150, :] = False; quiet[-150:, :] = False; quiet[:, :150] = False; quiet[:, -150:] = False
    yy, xx = np.nonzero(quiet)
    blocked = np.zeros(sci.shape, dtype=bool)
    px = []; py = []
    for y0, x0 in zip(yy, xx):
        if blocked[y0, x0]:
            continue
        px.append(int(x0)); py.append(int(y0))
        blocked[max(0, y0 - 20):y0 + 21, max(0, x0 - 20):x0 + 21] = True
        blocked[y0, :] = True  # unique row per planted aggressor: no two share a readout slot row
        if len(px) >= n:
            break
    return np.array(px), np.array(py)


def pooled_coef(agg):
    a = np.asarray(agg, dtype=float)
    while a.ndim > 1:
        a = a.sum(axis=0)
    C, sig, nu, nt = xtlib.coef_from_agg(a)
    return float(C), float(sig), float(nu), float(nt)


def main():
    xtlib.gate_or_exit("07_planted load wfi01")
    sci1, err1, dq1, _, _ = xtlib.fetch_frame(EXP, 1)
    bg1 = xtlib.block_median(sci1)
    sat1 = (dq1.astype(np.uint64) & np.uint64(2)) != 0
    satdil10 = ndimage.binary_dilation(sat1, structure=np.ones((3, 3), dtype=bool), iterations=10)
    satdil1 = xtlib.sat_dilated(dq1)
    px, py = quiet_positions(sci1, err1, dq1, bg1, satdil10, n=240)
    print("planted positions", len(px), flush=True)
    med_err1 = float(np.nanmedian(err1[np.isfinite(err1)]))
    Ap = 2000.0 * med_err1
    aa = np.full(len(px), Ap)
    parity = np.zeros(len(px), dtype=int)
    c = (px + 4) // 128; o = (px + 4) % 128
    rows = []
    # INTRA ALT-A ghost cells
    for Ctrue in [0.0, 1e-4, 3e-4, 1e-3, 3e-3]:
        xtlib.gate_or_exit("planted intra C=%g" % Ctrue)
        frame = sci1.copy()
        if Ctrue > 0:
            for i in range(len(px)):
                for ch in range(32):
                    if ch == c[i]:
                        continue
                    off = o[i] if ((ch - c[i]) % 2) == 0 else 127 - o[i]
                    vx = 128 * ch + off - 4
                    if 0 <= vx < 4088:
                        frame[py[i], vx] = np.float32(float(frame[py[i], vx]) + Ctrue * Ap)
        agg = xtlib.intra_aggregates(frame, err1, dq1, bg1, satdil1, px, py, aa, parity)
        del frame
        for fi, fam in enumerate(xtlib.FAMS_INTRA):
            for ci in range(5):
                sub = agg[:, :, fi, ci, :, :].sum(axis=(0, 1, 2))
                Crec, sig, nu, nt = pooled_coef(sub)
                rows.append(dict(kind="intra", fam=fam, ctrl=ci, C_true=Ctrue if fam == "ALT-A" and ci == 0 else 0.0,
                                 C_rec=Crec, sigma=sig, n_use=nu, n_tot=nt, Ap=Ap))
        print("intra Ctrue", Ctrue, "done", flush=True)
    del sci1, err1, dq1, bg1, satdil1, satdil10
    # INTER SAMEPOS cells wfi01 -> wfi02
    xtlib.gate_or_exit("07_planted load wfi02")
    sci2, err2, dq2, _, _ = xtlib.fetch_frame(EXP, 2)
    bg2 = xtlib.block_median(sci2)
    satdil2 = xtlib.sat_dilated(dq2)
    for Ctrue in [0.0, 1e-3]:
        xtlib.gate_or_exit("planted inter C=%g" % Ctrue)
        frame = sci2.copy()
        if Ctrue > 0:
            frame[py, px] = np.asarray(frame[py, px], dtype=np.float64) + Ctrue * Ap
            frame = frame.astype(np.float32)
        agg = xtlib.inter_aggregates_vsci(frame, err2, dq2, bg2, satdil2, px, py, aa)
        del frame
        for fi, fam in enumerate(xtlib.FAMS_INTER):
            for ci in range(3):
                Crec, sig, nu, nt = pooled_coef(agg[fi, ci])
                rows.append(dict(kind="inter_SAMEPOS_planted", fam=fam, ctrl=ci,
                                 C_true=Ctrue if fam == "SAMEPOS" and ci == 0 else 0.0,
                                 C_rec=Crec, sigma=sig, n_use=nu, n_tot=nt, Ap=Ap))
        print("inter Ctrue", Ctrue, "done", flush=True)
    os.makedirs("work/muse_kepcrosstalk", exist_ok=True)
    with open("work/muse_kepcrosstalk/planted.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    for r in rows:
        if r["ctrl"] == 0 and ((r["kind"] == "intra" and r["fam"] == "ALT-A") or
                               (r["kind"] == "inter_SAMEPOS_planted" and r["fam"] == "SAMEPOS")):
            ok = ""
            if r["C_true"] >= 3e-4 or (r["kind"] == "inter_SAMEPOS_planted" and r["C_true"] >= 1e-3):
                ok = "PASS" if abs(r["C_rec"] - r["C_true"]) <= max(0.35 * r["C_true"], 3 * r["sigma"]) else "FAIL"
            print("%s Ctrue=%g Crec=%.3e sigma=%.3e n=%g/%g %s" % (r["kind"], r["C_true"], r["C_rec"], r["sigma"], r["n_use"], r["n_tot"], ok), flush=True)
    print("PLANTED DONE Ap=%.6g med_err1=%.6g npos=%d" % (Ap, med_err1, len(px)), flush=True)


if __name__ == "__main__":
    main()
