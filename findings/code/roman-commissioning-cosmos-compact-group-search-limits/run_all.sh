#!/bin/sh
# muse_cosmcompact rebuild chain from the project root. Frozen rules: work/muse_cosmcompact/RULES.md
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
nice -n 19 ionice -c3 .venv/bin/python -u code/muse_cosmcompact/01_verify.py
nice -n 19 ionice -c3 .venv/bin/python -u code/muse_cosmcompact/02_groups.py
nice -n 19 ionice -c3 .venv/bin/python -u code/muse_cosmcompact/03_pixel.py
nice -n 19 ionice -c3 .venv/bin/python -u code/muse_cosmcompact/03b_verdicts.py
nice -n 19 ionice -c3 .venv/bin/python -u code/muse_cosmcompact/04_checks.py
nice -n 19 ionice -c3 .venv/bin/python -u code/muse_cosmcompact/05_summary.py
nice -n 19 ionice -c3 .venv/bin/python -u code/muse_cosmcompact/06_draft.py
