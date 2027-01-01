#!/bin/sh
# muse_gaiadr4brightflux pipeline, in order. Each step is a single gated worker
# (load<27 to start, threads=1, nice/ionice inside gated_run.py).
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_gaiadr4brightflux/gated_run.py"
$G .venv/bin/python code/muse_gaiadr4brightflux/01_select.py
$G .venv/bin/python code/muse_gaiadr4brightflux/02_measure.py
$G .venv/bin/python code/muse_gaiadr4brightflux/02b_planted.py
$G .venv/bin/python code/muse_gaiadr4brightflux/03_analyse.py
$G .venv/bin/python code/muse_gaiadr4brightflux/04b_stamps.py
$G .venv/bin/python code/muse_gaiadr4brightflux/04_fig.py
$G .venv/bin/python code/muse_gaiadr4brightflux/05_build_entry.py
echo "ALL DONE"
