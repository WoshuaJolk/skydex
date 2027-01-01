#!/bin/zsh
# muse_1026readnoise run order. Measurement worker step is gated (exits 75 without launching if load >= 40).
set -e
cd $(dirname "$0")/../.. || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
if [ ! -f data/index/exposures_1026.csv ]; then
  nice -n 19 ionice -c3 .venv/bin/python code/03_exposure_index.py 1026
fi
nice -n 19 ionice -c3 .venv/bin/python code/muse_1026readnoise/00_audit.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_1026readnoise/01_manifest.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_1026readnoise/03_planted.py
nice -n 19 ionice -c3 zsh code/muse_1026readnoise/run_gated.sh
nice -n 19 ionice -c3 .venv/bin/python code/muse_1026readnoise/04_summary.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_1026readnoise/05_make_entry.py
