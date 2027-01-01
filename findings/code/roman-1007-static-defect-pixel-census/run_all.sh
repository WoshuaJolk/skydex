#!/bin/sh
# muse_1007hotpixels rebuild in order. 1 worker, kurn only. Census/planted
# gate each unit on 1-min load (exit 3 at load>=40, rerun resumes from saved
# npz/csv; never start at load>=48). Threads=1 in every script before numpy.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P=.venv/bin/python
NICE="nice -n 19"
command -v ionice >/dev/null 2>&1 && NICE="nice -n 19 ionice -c3"
$NICE $P code/muse_1007hotpixels/00_inventory.py
$NICE $P code/muse_1007hotpixels/07_planted.py
$NICE $P code/muse_1007hotpixels/11_census.py
$NICE $P code/muse_1007hotpixels/12_analyze.py
$NICE $P code/muse_1007hotpixels/15_figs.py
$NICE $P code/muse_1007hotpixels/16_make_entry.py
