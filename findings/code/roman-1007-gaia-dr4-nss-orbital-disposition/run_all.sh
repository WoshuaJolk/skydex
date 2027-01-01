#!/bin/sh
# muse_1007nss pipeline in order. 1 worker; gated_run waits while 1-min
# load >= 40 and never starts at >= 48. Thread vars =1 (shell + scripts).
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=.venv/bin/python
G="$PY code/muse_1007nss/gated_run.py $PY"
$G code/muse_1007nss/00_audit.py
$G code/muse_1007nss/01a_probe.py
$G code/muse_1007nss/01_gaia_nss.py
$G code/muse_1007nss/02_footprint.py
$G code/muse_1007nss/03_roman.py
$G code/muse_1007nss/04_controls_planted.py
$G code/muse_1007nss/05_simbad.py
$G code/muse_1007nss/06_figs_entry.py
echo "ALL DONE"
