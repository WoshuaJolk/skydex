#!/bin/sh
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
nice -n 19 ionice -c3 .venv/bin/python code/muse_edfhotpixels/01_census.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_edfhotpixels/02_analyze.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_edfhotpixels/03_figs.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_edfhotpixels/04_make_entry.py
echo "stage with: sh skydex/muse_edfhotpixels/stage_muse_edfhotpixels.sh <scratch-checkout>"
