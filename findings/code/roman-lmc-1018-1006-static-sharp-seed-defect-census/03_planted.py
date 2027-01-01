#!/usr/bin/env python3
"""Planted validation of the empirical-static sharp-seed definition
(RULES.md frozen cells) on the excluded pilot frame. A planted pixel
is recovered (static cells) if it is a seed in the planted copies and
in >=3 of the 4 copies overall. Copies are the same frame with the
planting in the stated subset of copies."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, csv, time
sys.path.insert(0, "code/muse_lmchotpixels")
import numpy as np
from fetchlib import fetch_detexp, gate_wait
import detect_fast as dm

WORK = "work/muse_lmchotpixels"
gate_wait("planted")
sci0, err0, dq0, meta = fetch_detexp("1018", "r0101801003001001001_0001", 1, "f146")
sci0 = sci0.astype(np.float32); err = err0.astype(np.float32); dq = dq0
rng = np.random.default_rng(20261213)
med = np.nanmedian(sci0); pos = []; tries = 0
while len(pos) < 40 and tries < 300000:
    tries += 1
    y = int(rng.integers(10, 4078)); x = int(rng.integers(10, 4078))
    if np.isfinite(sci0[y, x]) and sci0[y, x] < med + 4 * err[y, x] and (int(dq[y, x]) & (2048 | 4096)) == 0 and np.all(np.isfinite(sci0[y-3:y+4, x-3:x+4])):
        if all(abs(y-y2) + abs(x-x2) > 14 for y2, x2 in pos):
            pos.append((y, x))
print("positions", len(pos), flush=True)

def moffat_stamp(amp):
    yy, xx = np.mgrid[-3:4, -3:4]; fwhm = 1.7
    alpha = fwhm / 2.3548 / np.sqrt(2 ** (1 / 2.5) - 1)
    s = (1 + (yy**2 + xx**2) / alpha**2) ** (-2.5)
    return amp * s / s.max()

def seed_set(sci):
    out = dm.detect(sci, err, dq, sign=+1)
    return set(zip(out["seed_y"].tolist(), out["seed_x"].tolist())), out

def run_cell(name, shape, sig, copies):
    """copies: list of copy indices (0..3) receiving the planting."""
    seed_counts = {p: 0 for p in pos}
    in_planted = {p: 0 for p in pos}
    for c in range(4):
        sci = sci0.copy()
        if c in copies:
            for (y, x) in pos:
                a = sig * err[y, x]
                if shape == "single":
                    sci[y, x] += a
                elif shape == "moffat":
                    sci[y-3:y+4, x-3:x+4] += moffat_stamp(a)
                else:
                    raise ValueError(shape)
        ss, _ = seed_set(sci)
        del sci
        for p in pos:
            hit = p in ss  # frozen: planted (centre) pixel itself must seed
            seed_counts[p] += int(hit)
            if c in copies:
                in_planted[p] += int(hit)
    n_static = sum(1 for p in pos if seed_counts[p] >= 3)
    n_seeded_all_planted = sum(1 for p in pos if in_planted[p] == len(copies))
    print(f"{name} {shape} sig={sig} copies={copies} static_rec={n_static}/{len(pos)} seeded_in_all_planted={n_seeded_all_planted}/{len(pos)}", flush=True)
    return dict(cell=name, shape=shape, sig=sig, copies="".join(str(c) for c in copies),
                rec_static=n_static, seeded_all_planted=n_seeded_all_planted, n=len(pos))

rows = []
for sig in (12, 20, 40):
    rows.append(run_cell("static_single", "single", sig, [0, 1, 2, 3]))
rows.append(run_cell("transient_single", "single", 20, [0]))
rows.append(run_cell("two_of_four_single", "single", 20, [0, 1]))
rows.append(run_cell("static_moffat", "moffat", 40, [0, 1, 2, 3]))
with open(f"{WORK}/planted.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("PLANTED_DONE", flush=True)
