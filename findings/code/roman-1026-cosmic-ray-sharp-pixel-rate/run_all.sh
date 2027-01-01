#!/bin/bash
# muse_1026cosmic pipeline (RULES.md). Each step gated: launched only while
# 1-min load < 40 (never >=48), 1 worker, nice -n 19 ionice -c3, threads=1.
set -e
cd "$(dirname "$0")/../.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_1026cosmic/gated_run.py .venv/bin/python"
$G code/muse_1026cosmic/01_inventory.py
$G code/muse_1026cosmic/02_pilot_planted.py
$G code/muse_1026cosmic/03_census.py
$G code/muse_1026cosmic/04_analyze.py
$G code/muse_1026cosmic/05_catrows.py
$G code/muse_1026cosmic/06_figures.py
$G code/muse_1026cosmic/07_make_entry.py
echo "ALL_DONE: outputs in work/muse_1026cosmic; draft in skydex/muse_1026cosmic"
