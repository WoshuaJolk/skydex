#!/bin/sh
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
cd "."
nice -n 19 ionice -c3 .venv/bin/python code/muse_ecliptichotpixels/00_inventory.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_ecliptichotpixels/02_planted.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_ecliptichotpixels/01_census.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_ecliptichotpixels/03_analyze.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_ecliptichotpixels/04_figs.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_ecliptichotpixels/05_make_entry.py
