#!/bin/sh
# muse_1043colvar213 chain, in order. 1 worker; start workers only while
# 1-min load < 40, never >= 48 (scripts check and wait/abort).
# Run from project root: sh code/muse_1043colvar213/run_all.sh
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=.venv/bin/python
nice -n 19 $PY code/muse_1043colvar213/00_audit.py
nice -n 19 $PY code/muse_1043colvar213/01_download.py
nice -n 19 $PY code/muse_1043colvar213/02_build.py
nice -n 19 $PY code/muse_1043colvar213/03_gates.py
nice -n 19 $PY code/muse_1043colvar213/03b_amended.py
nice -n 19 $PY code/muse_1043colvar213/04_planted.py
nice -n 19 $PY code/muse_1043colvar213/05_pixel.py
nice -n 19 $PY code/muse_1043colvar213/05b_latent.py
nice -n 19 $PY code/muse_1043colvar213/06_known.py
nice -n 19 $PY code/muse_1043colvar213/06b_gaia.py
nice -n 19 $PY code/muse_1043colvar213/07_figs.py
# after inspecting fig4_pixels.png myself, write pixel_verdict.csv and skydex_flags.csv, then:
nice -n 19 $PY code/muse_1043colvar213/08_verdicts.py
nice -n 19 $PY code/muse_1043colvar213/09_entry.py
