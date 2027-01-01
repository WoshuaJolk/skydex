#!/bin/bash
# muse_lmchotpixels pipeline (see RULES.md). Each step gated: launched only
# while 1-min load < 40 (never at >= 48), 1 worker, nice -n 19
# (ionice -c3 where available), single-threaded numeric env.
# Run from the project root.
set -e
cd "$(dirname "$0")/../.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_lmchotpixels/gated_run.py .venv/bin/python"
$G code/muse_lmchotpixels/01_inventory.py
$G code/muse_lmchotpixels/02_pilot_timing.py
$G code/muse_lmchotpixels/03_planted.py
$G code/muse_lmchotpixels/04_census.py
$G code/muse_lmchotpixels/05_analyze.py
$G code/muse_lmchotpixels/06_figures.py
$G code/muse_lmchotpixels/07_make_entry.py
echo "ALL_DONE: outputs in work/muse_lmchotpixels; draft in skydex/muse_lmchotpixels"
