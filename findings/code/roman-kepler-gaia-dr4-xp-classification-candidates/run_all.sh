#!/bin/sh
# muse_kepxp4 pipeline in order. Run from project root. Sequential TAP only (UA sky-kepxp4/1.0).
set -e
PY=.venv/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
nice -n 19 ionice -c3 $PY code/muse_kepxp4/00_canary.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/01_sample.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/02_gaia_cones.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/02b_retry_failed.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/03_match.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/04_apxp_fetch.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/04b_retry_missing.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/05_classify.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/06_controls.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/07_dedupe.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/07b_kepnss_dedupe.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/08_pixel_prep.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/09_pixel.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/09b_latent.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/10_figures_tables.py
nice -n 19 ionice -c3 $PY code/muse_kepxp4/11_make_entry.py
