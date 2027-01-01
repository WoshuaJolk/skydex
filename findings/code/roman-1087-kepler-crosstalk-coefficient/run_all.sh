#!/bin/sh
# muse_kepcrosstalk rebuild in order. 1 worker. Each compute script gates
# each unit on 1-min load (exit 3 at load>=40, rerun resumes from saved
# chunks; never start at load>=48). Threads=1 in every script before numpy.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P=.venv/bin/python
NICE="nice -n 19"
command -v ionice >/dev/null 2>&1 && NICE="nice -n 19 ionice -c3"
$NICE $P code/muse_kepcrosstalk/00_inventory.py
$NICE $P code/muse_kepcrosstalk/07_planted.py
$NICE $P code/muse_kepcrosstalk/11_passA_intra.py
$NICE $P code/muse_kepcrosstalk/12_passB_inter.py
$NICE $P code/muse_kepcrosstalk/13_analyze.py
$NICE $P code/muse_kepcrosstalk/15_figs.py
$NICE $P code/muse_kepcrosstalk/16_make_entry.py
