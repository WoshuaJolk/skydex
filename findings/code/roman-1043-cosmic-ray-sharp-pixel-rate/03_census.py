#!/usr/bin/env python3
"""Census over the frozen 24 exposures x 9 detectors = 216 detector-exposures
(RULES.md). Per detector-exposure: gated fetch, detect_both (PR923 frozen
detector), save npz with real/inverted clusters, seed pixels, HOT/WARM and
DNU pixel lists. Resumable."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys
import time

import numpy as np

sys.path.insert(0, "code/muse_1043cosmic")
import detect_fast as dm  # noqa: E402
from fetchlib import fetch_detexp, gate_wait, load1  # noqa: E402

WORK = "work/muse_1043cosmic"
OUT = f"{WORK}/chunks"
os.makedirs(OUT, exist_ok=True)
SEL_D = [1, 3, 5, 7, 9, 11, 13, 15, 17]


def pack(cl):
    if not cl:
        return dict(y=np.array([], int), x=np.array([], int), npix=np.array([], int),
                    sigN=np.array([]), sigB=np.array([]), nmr=np.array([]), s3=np.array([]),
                    s5=np.array([]), dq_peak=np.array([], int), dq_any_jump=np.array([], int),
                    pix_y=np.array([], int), pix_x=np.array([], int), pix_start=np.array([0], int))
    ys = []; xs = []; starts = [0]
    for c in cl:
        ys += c["ys"]; xs += c["xs"]; starts.append(len(ys))
    return dict(y=np.array([c["y"] for c in cl]), x=np.array([c["x"] for c in cl]),
                npix=np.array([c["npix"] for c in cl]), sigN=np.array([c["sigN"] for c in cl]),
                sigB=np.array([c["sigB"] for c in cl]), nmr=np.array([c["neigh_max_ratio"] for c in cl]),
                s3=np.array([c["sum3_ratio"] for c in cl]), s5=np.array([c["sum5_ratio"] for c in cl]),
                dq_peak=np.array([c["dq_peak"] for c in cl]),
                dq_any_jump=np.array([c["dq_any_jump"] for c in cl]),
                pix_y=np.array(ys, int), pix_x=np.array(xs, int), pix_start=np.array(starts, int))


def main():
    sel = []
    for line in open(f"{WORK}/selected_exposures.txt"):
        p = line.split()
        if len(p) == 4:
            sel.append((int(p[0]), p[1], p[2].lower(), p[3]))
    print("selected exposures:", len(sel), sel, "\n detectors:", SEL_D, flush=True)
    total = len(sel) * len(SEL_D)
    done = 0
    for epoch, date, filt, exp in sel:
        for d in SEL_D:
            out = f"{OUT}/e{epoch}_{date}_{filt}_{exp}_wfi{d:02d}.npz"
            if os.path.exists(out):
                done += 1
                continue
            gate_wait(f"e{epoch} {date} {filt} {exp} wfi{d:02d}")
            t0 = time.time()
            sci, err, dq, exptime, mode = fetch_detexp(exp, d, filt)
            tdl = time.time() - t0
            t1 = time.time()
            both = dm.detect_both(sci, err, dq)
            tp = time.time() - t1
            hw_y, hw_x = np.nonzero(((dq.astype(np.uint64) & (2048 | 4096)) != 0)
                                    & np.isfinite(sci) & np.isfinite(err))
            dn_y, dn_x = np.nonzero(((dq.astype(np.uint64) & 1) != 0)
                                    & np.isfinite(sci) & np.isfinite(err))
            data = dict(epoch=epoch, date=date, filt=filt, exp=exp, det=d, exptime=exptime,
                        valid_count=both["valid_count"], mode=mode,
                        n_real=len(both["real"]), n_inv=len(both["inv"]),
                        dl_sec=tdl, parse_sec=tp,
                        seed_y=both["seed_y"], seed_x=both["seed_x"],
                        hw_y=hw_y.astype(np.int32), hw_x=hw_x.astype(np.int32),
                        dn_y=dn_y.astype(np.int32), dn_x=dn_x.astype(np.int32))
            for pre, cl in [("r", both["real"]), ("i", both["inv"])]:
                for k, v in pack(cl).items():
                    data[pre + "_" + k] = v
            np.savez_compressed(out, **data)
            done += 1
            print(f"done {done}/{total} e{epoch} {date} {filt} {exp} wfi{d:02d} real={len(both['real'])} "
                  f"inv={len(both['inv'])} fetch={tdl:.0f}s({mode}) detect={tp:.0f}s load={load1():.1f}",
                  flush=True)
            del sci, err, dq, both
    print("CENSUS_COMPLETE", done, flush=True)


if __name__ == "__main__":
    main()
