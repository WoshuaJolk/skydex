#!/bin/zsh
# muse_eclipticreadnoise run order. Measurement worker is gated (exits 75 without launching if load >= 40).
set -e
cd $(dirname "$0")/../.. || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
nice -n 19 ionice -c3 .venv/bin/python code/muse_eclipticreadnoise/00_audit.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_eclipticreadnoise/01_manifest.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_eclipticreadnoise/03_planted.py
nice -n 19 ionice -c3 zsh code/muse_eclipticreadnoise/run_gated.sh
nice -n 19 ionice -c3 .venv/bin/python code/muse_eclipticreadnoise/04_summary.py
nice -n 19 ionice -c3 .venv/bin/python code/muse_eclipticreadnoise/05_make_entry.py
