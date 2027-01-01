#!/bin/sh
# muse_pndeep pipeline in order (1 worker, nice/ionice, threads=1; gate load<35 per launch).
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P=.venv/bin/python
L=$(cut -d' ' -f1 /proc/loadavg); echo "load $L"
$P code/muse_pndeep/00_stepzero.py
$P code/muse_pndeep/01_simbad.py
$P code/muse_pndeep/01b_fetch1049.py
$P code/muse_pndeep/02_build.py
$P code/muse_pndeep/02a_build_cosmos.py
$P code/muse_pndeep/03_select.py
$P code/muse_pndeep/04_pixel.py
$P code/muse_pndeep/05_disposition.py
$P code/muse_pndeep/06_figures.py
$P code/muse_pndeep/07_make_entry.py
$P code/muse_pndeep/08_bundle.py
echo DONE_ALL
