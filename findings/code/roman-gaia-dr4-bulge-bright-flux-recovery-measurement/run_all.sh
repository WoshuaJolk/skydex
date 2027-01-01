#!/bin/sh
# muse_bulgebrightflux pipeline, in order. Each step is a single gated worker
# (wait while 1-min load >=40, never start at >=48, threads=1, nice/ionice inside gated_run.py).
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
G=".venv/bin/python code/muse_bulgebrightflux/gated_run.py"
 .venv/bin/python code/muse_bulgebrightflux/01_select.py
 .venv/bin/python code/muse_bulgebrightflux/02_measure.py
 .venv/bin/python code/muse_bulgebrightflux/02b_planted.py
 .venv/bin/python code/muse_bulgebrightflux/03_analyse.py
 .venv/bin/python code/muse_bulgebrightflux/04_fig.py
 .venv/bin/python code/muse_bulgebrightflux/05_build_entry.py
echo "ALL DONE"
