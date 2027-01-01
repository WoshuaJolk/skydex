#!/bin/sh
# muse_kepnonlin run_all: run from project root. 1 gated worker at a time
# (wait while 1-min load >=40, never start >=48), nice/ionice, threads=1.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=.venv/bin/python
G="$PY code/muse_kepnonlin/gated_run.py $PY"
cd "$(dirname "$0")/../.." 2>/dev/null || true
$G code/muse_kepnonlin/00_inventory.py
$G code/muse_kepnonlin/01_build.py
$G code/muse_kepnonlin/02_scan.py
$G code/muse_kepnonlin/03_fit.py
$G code/muse_kepnonlin/04_analyze.py
$G code/muse_kepnonlin/05_planted.py
$G code/muse_kepnonlin/06_pixels.py
$G code/muse_kepnonlin/07_figs.py
$G code/muse_kepnonlin/08_entry.py
