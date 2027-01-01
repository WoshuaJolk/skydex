#!/usr/bin/env python3
"""Pilot timing ONLY (excluded from all rates, RULES.md): fetch the pilot
detector-exposure (date0 sorted index 0, wfi01), time fetch + detect_both.
Counts are not used for any rate or sample decision."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json
import sys
import time

sys.path.insert(0, "code/muse_m13cosmic")
import detect_fast as dm  # noqa: E402
from fetchlib import fetch_detexp, gate_wait  # noqa: E402

WORK = "work/muse_m13cosmic"
info = json.load(open(f"{WORK}/l2_keys.json"))
exp = info["pilot"]
gate_wait("pilot")
t0 = time.time()
sci, err, dq, exptime, mode = fetch_detexp(exp, 1)
tdl = time.time() - t0
t1 = time.time()
both = dm.detect_both(sci, err, dq)
tp = time.time() - t1
msg = (f"pilot {exp} wfi01 mode={mode} exptime={exptime:.5f} fetch={tdl:.1f}s detect={tp:.1f}s "
       f"512+... shape={sci.shape} (counts calibration-only, excluded from rates)")
print(msg, flush=True)
with open(f"{WORK}/pilot_timing.txt", "w") as fh:
    fh.write(msg + "\n")
print("PILOT_DONE", flush=True)
