#!/bin/bash
# Repeats everything from the public archive. Usage: run_all.sh RAWDIR OUTDIR   (about 45 minutes on 4 cores, 0.5 GB of downloads)
# Needs Python 3 with numpy, scipy, astropy, numba, matplotlib. Only the code in this folder is used.
# Change the source list at the top of rx.py to check another RXTE source; it needs a position and the observation numbers.
set -e; C="$(cd "$(dirname "$0")" && pwd)"; RAW=$1; T=$2/tables; F=$2/plots; mkdir -p "$RAW" "$T" "$F"; PY="${PYTHON:-python3}"; export NUMBA_NUM_THREADS=4
$PY $C/00_fetch.py $RAW 30411-01-0{3,4,5,7}-00 95085-09-01-0{0,1,2} 95085-09-02-0{0,1,2} 93064-02-01-0{0,1,2,3} 95085-03-01-0{0,1,2} 95085-03-02-0{0,1} 93064-01-01-0{0,1,2,3,4,5,6,7,8} 93064-01-01-10
TH=$(mktemp -d); $PY $C/10_search.py $RAW $TH j1808 thin=0.05 dwells=0,4,7,10,12; for x in json npz; do mv $TH/stepA_j1808.$x $T/stepA_j1808_thin.$x; done
for s in j1749 blank t432 t329; do $PY $C/10_search.py $RAW $T $s; done; for s in blank t432 t329; do $PY $C/10_search.py $RAW $T $s 72 249 _hi; done
$PY $C/20_orbit.py $RAW $T j1808 400.975 dt=2 thin=0.028 dwells=0,4,7,10,12; $PY $C/20_orbit.py $RAW $T j1749 1035.9 half=0.5 fd=1.2e-4 Pmin=4000; $PY $C/20_orbit.py $RAW $T j1749 517.95 dt=2
$PY $C/20_orbit.py $RAW $T t432 431.6; $PY $C/20_orbit.py $RAW $T t329 329.1
$PY $C/30_checks.py $RAW $T t432 $T/orbit_t432_432.json; $PY $C/30_checks.py $RAW $T t329 $T/orbit_t329_329.json
$PY $C/35_spacecraft_factor.py $RAW x t432 431.6 -1 0 0.5 0.6 0.7 0.8 0.9 1 1.1 1.2 1.3 2 > $T/spacecraft_factor_t432.jsonl; $PY $C/35_spacecraft_factor.py $RAW x t329 329.1 0 -1 > $T/spacecraft_factor_t329.jsonl
$PY $C/40_predict.py $RAW $T t432 431.6 only=even ntop=300   # the second try, which failed (for the first, see README.md)
$PY $C/40_predict.py $RAW $T t432 431.6 only=odd; $PY $C/40_predict.py $RAW $T t432 431.6 only=even ntop=150 sectors=6 tag=_dense; $PY $C/40_predict.py $RAW $T t432 431.6 only=loo; $PY $C/40_predict.py $RAW $T t329 329.1; $PY $C/40_predict.py $RAW $T t329 329.1 new=t329new
$PY $C/50_plants.py $RAW $T t432 0.039 0 18; $PY $C/60_elsewhere.py $RAW $T 431.7008 j1749 blank t329; $PY $C/60_elsewhere.py $RAW $T 329.0634 j1749 blank t432
for s in t432 t329; do $PY $C/70_position.py $RAW $T $s; done; $PY $C/80_bursts.py $RAW $T t432 431.7008; $PY $C/80_bursts.py $RAW $T t329 329.0634; $PY $C/90_figures.py $RAW $T $F
