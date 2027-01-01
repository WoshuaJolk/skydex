#!/usr/bin/env python3
"""Planted recovery on the pilot frame (excluded exposure, RULES.md frozen
cells: single/pair/triple x sig 12/20/40, 40 positions, seed 20261213).
Mirror of PR923 07_planted.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv
import json
import sys
import time

import numpy as np

sys.path.insert(0, "code/muse_m13cosmic")
import detect_fast as dm  # noqa: E402
from fetchlib import fetch_detexp, gate_wait  # noqa: E402

WORK = "work/muse_m13cosmic"
info = json.load(open(f"{WORK}/l2_keys.json"))
exp = info["pilot"]
gate_wait("planted")
sci0, err, dq, exptime, mode = fetch_detexp(exp, 1)
sci0 = sci0.astype(np.float64)
err64 = err.astype(np.float64)
rng = np.random.default_rng(20261213)
med = np.nanmedian(sci0)
pos = []
tries = 0
while len(pos) < 40 and tries < 300000:
    tries += 1
    y = int(rng.integers(10, 4078)); x = int(rng.integers(10, 4078))
    if np.isfinite(sci0[y, x]) and sci0[y, x] < med + 4 * err64[y, x] and (int(dq[y, x]) & (2048 | 4096)) == 0 \
            and np.all(np.isfinite(sci0[y - 3:y + 4, x - 3:x + 4])):
        if all(abs(y - y2) + abs(x - x2) > 14 for y2, x2 in pos):
            pos.append((y, x))
print("positions", len(pos), flush=True)
rows = []
for shape in ["single", "pair_h", "triple_L"]:
    for sig in [12, 20, 40]:
        sci = sci0.copy()
        for (y, x) in pos:
            a = sig * err64[y, x]
            if shape == "single":
                sci[y, x] += a
            elif shape == "pair_h":
                sci[y, x] += a; sci[y, x + 1] += 0.8 * a
            else:
                sci[y, x] += a; sci[y, x + 1] += 0.7 * a; sci[y + 1, x] += 0.6 * a
        t = time.time()
        out = dm.detect(sci, err64, dq, sign=+1)
        cl = out["clusters"]
        clean = [c for c in cl if not any((int(dq[yy, xx]) & (2048 | 4096)) != 0
                                          for yy, xx in zip(c["ys"], c["xs"]))]
        rec = sum(1 for (y, x) in pos
                  if any(abs(c["y"] - y) <= 1 and abs(c["x"] - x) <= 1 for c in clean))
        print(shape, sig, "rec", rec, "/", len(pos), "cleanclusters", len(clean),
              "sec", round(time.time() - t, 1), flush=True)
        rows.append((shape, sig, rec, len(pos), len(clean)))
with open(f"{WORK}/planted.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["shape", "sig", "rec", "n", "clean_clusters_total"])
    w.writerows(rows)
print("PLANTED_DONE", flush=True)
