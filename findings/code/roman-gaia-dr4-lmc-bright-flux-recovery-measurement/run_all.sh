#!/bin/sh
set -e
# Run from project root. Each compute step gated (load<40, never >=48), 1 worker, nice/ionice, threads=1.
PY=.venv/bin/python
$PY code/muse_gaiadr4lmcbright/gated_run.py $PY code/muse_gaiadr4lmcbright/01_select.py
$PY code/muse_gaiadr4lmcbright/gated_run.py $PY code/muse_gaiadr4lmcbright/02_measure.py
$PY code/muse_gaiadr4lmcbright/gated_run.py $PY code/muse_gaiadr4lmcbright/02b_planted.py
$PY code/muse_gaiadr4lmcbright/gated_run.py $PY code/muse_gaiadr4lmcbright/03_analyse.py
$PY code/muse_gaiadr4lmcbright/gated_run.py $PY code/muse_gaiadr4lmcbright/04_fig.py
$PY code/muse_gaiadr4lmcbright/gated_run.py $PY code/muse_gaiadr4lmcbright/05_build_entry.py
