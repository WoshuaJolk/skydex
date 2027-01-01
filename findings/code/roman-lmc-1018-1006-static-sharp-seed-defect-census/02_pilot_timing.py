#!/usr/bin/env python3
"""Pilot timing ONLY (excluded from all counts): fetch/detect one
detector-exposure (1018A index 0, wfi01) via range reads."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, time
sys.path.insert(0, "code/muse_lmchotpixels")
import numpy as np
from fetchlib import fetch_detexp, gate_wait
import detect_fast as dm

WORK = "work/muse_lmchotpixels"
os.makedirs(WORK, exist_ok=True)
gate_wait("pilot")
t = time.time()
sci, err, dq, meta = fetch_detexp("1018", "r0101801003001001001_0001", 1, "f146")
tf = time.time() - t
t = time.time()
out = dm.detect_both(sci, err, dq)
td = time.time() - t
line = (f"pilot 1018 r0101801003001001001_0001 wfi01 fetch={tf:.1f}s detect_both={td:.1f}s "
        f"shape={sci.shape} exptime_meta={meta.get('exptime')} njy_per_pix={meta.get('njy_per_pix')} "
        f"valid={out['valid_count']} real_clusters={len(out['real'])} inv_clusters={len(out['inv'])} "
        f"seeds={len(out['seed_y'])} (calibration only, excluded from all counts)")
print(line, flush=True)
open(f"{WORK}/pilot.txt", "w").write(line + "\n")
print("PILOT_DONE", flush=True)
