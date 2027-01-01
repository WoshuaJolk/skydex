#!/bin/bash
# muse_lmcebsat chain, in order. Rules were frozen (work RULES.md, 2026-12-13)
# before 01_measure.py was run; see Amendment A1 in RULES.md for typo fixes.
set -e
cd the project root
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
nice -n 19 ionice -c3 .venv/bin/python -u -W ignore code/muse_lmcebsat/00_stepzero.py
nice -n 19 ionice -c3 .venv/bin/python -u -W ignore code/muse_lmcebsat/01_measure.py
nice -n 19 ionice -c3 .venv/bin/python -u -W ignore code/muse_lmcebsat/02_fig.py
nice -n 19 ionice -c3 .venv/bin/python -u -W ignore code/muse_lmcebsat/03_entry.py
