#!/bin/bash
# muse_1043brightflux pipeline, run from the project root. 1 worker; load gate in 01_download.py.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=${PY:-.venv/bin/python}
nice -n 19 $PY code/muse_1043brightflux/00_bucket.py
nice -n 19 $PY code/muse_1043brightflux/01_download.py
nice -n 19 $PY code/muse_1043brightflux/02_gaia.py
nice -n 19 $PY code/muse_1043brightflux/03_match.py
nice -n 19 $PY code/muse_1043brightflux/04_gates.py
nice -n 19 $PY code/muse_1043brightflux/05_planted.py
nice -n 19 $PY code/muse_1043brightflux/06_pixel_skydex.py
nice -n 19 $PY code/muse_1043brightflux/07_figs.py
nice -n 19 $PY code/muse_1043brightflux/08_entry.py
