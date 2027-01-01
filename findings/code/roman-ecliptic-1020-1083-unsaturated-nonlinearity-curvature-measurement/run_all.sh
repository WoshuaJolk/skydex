#!/bin/sh
# muse_eclipticnonlin pipeline (see RULES.md in the bundle). Each step gated:
# wait while 1-min load >=40, never start at >=48, 1 worker, nice/ionice, threads=1.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_eclipticnonlin/gated_run.py .venv/bin/python"
$G code/muse_eclipticnonlin/00_audit.py
$G code/muse_eclipticnonlin/01_build.py
$G code/muse_eclipticnonlin/02_measure.py
$G code/muse_eclipticnonlin/03_diag_pixels.py
$G code/muse_eclipticnonlin/04_figs.py
$G code/muse_eclipticnonlin/05_entry.py
echo "ALL_DONE: outputs in work/muse_eclipticnonlin; draft in skydex/muse_eclipticnonlin"
