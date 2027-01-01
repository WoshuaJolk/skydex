#!/bin/zsh
# Gated launcher for the single muse_eclipticreadnoise measurement worker.
# Brief gates: launch only while 1-min load below 40; never at >=48; exit 75 if closed.
cd $(dirname "$0")/../.. || exit 1
load1=$(cut -d" " -f1 /proc/loadavg)
echo "$(date -u +%FT%TZ) gate load1=$load1"
ok=$(awk -v l="$load1" "BEGIN{print (l < 40 && l < 48) ? 1 : 0}")
if [ "$ok" != "1" ]; then
  echo "LOAD GATE CLOSED: not launching worker"
  exit 75
fi
exec nice -n 19 ionice -c3 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 .venv/bin/python code/muse_eclipticreadnoise/02_measure.py
