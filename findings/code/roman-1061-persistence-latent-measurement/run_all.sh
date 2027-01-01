#!/bin/sh
set -e
cd "$(dirname "$0")/../.." || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=.venv/bin/python
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/01_inventory.py
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/02_select.py
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/03_measure.py
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/03b_planted.py
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/03c_planted.py
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/04_bracket.py
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/05_outliers.py
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/06_fig.py
nice -n 19 ionice -c3 "$PY" code/muse_1061persistence/07_entry.py
