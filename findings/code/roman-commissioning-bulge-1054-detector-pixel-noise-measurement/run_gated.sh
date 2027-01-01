#!/bin/zsh
# Gated launcher for the single muse_bulgereadnoise measurement worker.
# PLAN_BACKGROUND.md gate: wait while 1-min load >= 40, never start at >= 48.
cd $(dirname "$0")/../.. || exit 1
load1=$(cut -d' ' -f1 /proc/loadavg)
echo "$(date -u +%FT%TZ) gate load1=$load1"
ok=$(awk -v l="$load1" 'BEGIN{print (l < 40) ? 1 : 0}')
never=$(awk -v l="$load1" 'BEGIN{print (l >= 48) ? 1 : 0}')
if [ "$never" = "1" ] || [ "$ok" != "1" ]; then
  echo "LOAD GATE CLOSED: not launching worker"
  exit 75
fi
exec nice -n 19 ionice -c3 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 .venv/bin/python code/muse_bulgereadnoise/02_measure.py
