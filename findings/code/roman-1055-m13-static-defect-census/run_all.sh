#!/bin/sh
# muse_m13hotpixels rebuild in order. 1 worker. Census/planted wait while
# 1-min load >=40 before each fetch (never start at >=48). Threads=1 in
# every script before numpy import. Resumable: census skips saved npz.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P=.venv/bin/python
NICE="nice -n 19"
command -v ionice >/dev/null 2>&1 && NICE="nice -n 19 ionice -c3"
$NICE $P code/muse_m13hotpixels/00_inventory.py
$NICE $P code/muse_m13hotpixels/07_planted.py
$NICE $P code/muse_m13hotpixels/11_census.py
$NICE $P code/muse_m13hotpixels/12_analyze.py
$NICE $P code/muse_m13hotpixels/15_figs.py
$NICE $P code/muse_m13hotpixels/16_make_entry.py
