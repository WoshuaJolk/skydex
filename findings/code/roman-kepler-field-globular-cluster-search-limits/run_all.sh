#!/bin/sh
# muse_kepgc pipeline, in order. Run from project root. Single worker; every
# python step sets single-threaded library env vars before importing numpy.
set -e
PY=.venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
nice -n 19 ionice -c3 $PY code/muse_kepgc/01_calibrate.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/02_sample.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/03_scan.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/diag_controls.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/04_displaced.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/05_inject.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/06_simbad.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/07_pixel2.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/08_relaxed.py
nice -n 19 ionice -c3 $PY code/muse_kepgc/09_make_entry.py
