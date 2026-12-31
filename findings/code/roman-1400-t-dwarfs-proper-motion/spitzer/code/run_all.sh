#!/bin/sh
# sh run_all.sh RAWDIR   repeats everything up to the gates. RAWDIR gets 7.8 GB; delete it afterward.
# Needs python3 with numpy, scipy, pandas, astropy, matplotlib, requests. About 20 minutes of download and 3 of computing on 4 cores.
set -e; RAW=$(mkdir -p "$1"; cd "$1"; pwd); cd "$(dirname "$0")"; export SPITZER_RAW="$RAW" OMP_NUM_THREADS=1; mkdir -p ../plots; cp ../../candidates.csv ../../extra.csv ../tables/
python3 01_fetch.py "$RAW"; python3 02_controls.py; python3 03_gates.py; python3 04_red_stars.py
# SPITZER_NOISE=region repeats the first control run. Then: 06_measure.py measure, 07_neighbors.py, 08_catalog.py.
