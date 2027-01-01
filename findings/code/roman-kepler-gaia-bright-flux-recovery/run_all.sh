#!/bin/sh
# muse_kepbrightflux run_all: run from project root. 1 gated worker at a time
# (wait while 1-min load >=40, never start >=48), nice/ionice, threads=1.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=.venv/bin/python
G="$PY code/muse_kepbrightflux/gated_run.py $PY"
cd "$(dirname "$0")/../.." 2>/dev/null || true
$G code/muse_kepbrightflux/00_stepzero.py
$G code/muse_kepbrightflux/01_build.py
$G code/muse_kepbrightflux/02_select.py
$G code/muse_kepbrightflux/03_planted.py
$G code/muse_kepbrightflux/04_measure.py
$G code/muse_kepbrightflux/05_analyze.py
$G code/muse_kepbrightflux/06_repeat.py
$G code/muse_kepbrightflux/07_vet.py
$G code/muse_kepbrightflux/08_figs.py
$G code/muse_kepbrightflux/09_entry.py
