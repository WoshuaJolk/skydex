#!/bin/bash
# muse_m13cosmic pipeline (see RULES.md). Each step gated: launched only
# while 1-min load < 40 (never at >= 48), 1 worker, nice -n 19
# (ionice -c3 where available), single-threaded numeric env.
# Run from the project root.
set -e
cd "$(dirname "$0")/../.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_m13cosmic/gated_run.py .venv/bin/python"
$G code/muse_m13cosmic/01_inventory.py
$G code/muse_m13cosmic/02_pilot_timing.py
$G code/muse_m13cosmic/03_planted.py
$G code/muse_m13cosmic/04_census.py
$G code/muse_m13cosmic/05_analyze.py
$G code/muse_m13cosmic/06_catrows.py
$G code/muse_m13cosmic/07_figures.py
$G code/muse_m13cosmic/08_make_entry.py
echo "ALL_DONE: outputs in work/muse_m13cosmic; draft in skydex/muse_m13cosmic"
