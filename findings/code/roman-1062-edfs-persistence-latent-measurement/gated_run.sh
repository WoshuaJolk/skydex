#!/bin/bash
# gated_run.sh — launch the 02_measure worker behind the load gate (RULES 2026-12-14):
# start only while 1-min load < 27; if >= 40 wait in a loop; never start at >= 48.
set -u
cd the project root
W=work/muse_edfpersistence
while true; do
  L=$(cut -d' ' -f1 /proc/loadavg)
  if awk "BEGIN{exit !($L >= 48)}"; then echo "load $L >= 48, aborting launch" >&2; exit 1; fi
  if awk "BEGIN{exit !($L < 27)}"; then break; fi
  echo "load $L >= 27, waiting (gate; abort at >=48)"
  sleep 60
done
echo "launching 02_measure at load $(cut -d' ' -f1 /proc/loadavg)"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  nohup nice -n 19 ionice -c3 .venv/bin/python code/muse_edfpersistence/02_measure.py \
  >> $W/02_measure.log 2>&1 &
echo "started pid $!"
