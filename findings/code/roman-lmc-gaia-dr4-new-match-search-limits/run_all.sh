#!/bin/sh
# muse_lmcdr4new pipeline. Run from project root. Check the 1-min load (<35)
# before launching; 1 worker, nice/ionice, single-threaded env in each script.
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=.venv/bin/python
L=$(cut -d' ' -f1 /proc/loadavg); echo "load $L"
nice -n 19 ionice -c3 $PY code/muse_lmcdr4new/00_stepzero.py
nice -n 19 ionice -c3 $PY code/muse_lmcdr4new/00b_westfill.py
nice -n 19 ionice -c3 $PY code/muse_lmcdr4new/01_prep_gaia.py
nice -n 19 ionice -c3 $PY code/muse_lmcdr4new/02_match.py
nice -n 19 ionice -c3 $PY code/muse_lmcdr4new/03_candidates.py
nice -n 19 ionice -c3 $PY code/muse_lmcdr4new/04_pixels.py
nice -n 19 ionice -c3 $PY code/muse_lmcdr4new/05_summary.py
nice -n 19 ionice -c3 $PY code/muse_lmcdr4new/06_draft.py
echo "PIPELINE DONE"
