#!/bin/bash
# muse_eclipticbf pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 ionice -c3, single-threaded numeric env. Run from the project root on kurn.
set -e
cd "$(dirname "$0")/../.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_eclipticbf/gated_run.py .venv/bin/python"
$G code/muse_eclipticbf/01_audit.py
$G code/muse_eclipticbf/02_build_slim.py
$G code/muse_eclipticbf/03_measure.py
$G code/muse_eclipticbf/04_pixels.py
$G code/muse_eclipticbf/05_figures.py
$G code/muse_eclipticbf/06_summary.py
echo "ALL_DONE: outputs in work/muse_eclipticbf; draft in skydex/muse_eclipticbf"
