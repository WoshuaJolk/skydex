#!/bin/bash
# muse_eclipticpsfspatial pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 (ionice -c3 where available), single-threaded numeric env.
# Run from the project root.
set -e
cd "$(dirname "$0")/../.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_eclipticpsfspatial/gated_run.py .venv/bin/python"
$G code/muse_eclipticpsfspatial/01_inventory.py
$G code/muse_eclipticpsfspatial/02_build_slim.py
$G code/muse_eclipticpsfspatial/03_measure.py
$G code/muse_eclipticpsfspatial/04_figures.py
$G code/muse_eclipticpsfspatial/05_summary.py
echo "ALL_DONE: outputs in work/muse_eclipticpsfspatial; draft in skydex/muse_eclipticpsfspatial"
