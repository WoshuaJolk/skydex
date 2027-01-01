#!/bin/bash
# muse_m13psfspatial pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 (ionice -c3 where available), single-threaded numeric env.
# Run from the project root.
set -e
cd "$(dirname "$0")/../.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_m13psfspatial/gated_run.py .venv/bin/python"
$G code/muse_m13psfspatial/01_inventory.py
$G code/muse_m13psfspatial/02_build_slim.py
$G code/muse_m13psfspatial/03_measure.py
$G code/muse_m13psfspatial/04_figures.py
$G code/muse_m13psfspatial/05_summary.py
echo "ALL_DONE: outputs in work/muse_m13psfspatial; draft in skydex/muse_m13psfspatial"
