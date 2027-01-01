#!/bin/sh
# gated single-worker launcher for muse_bulgeskyflat (RULES machine discipline).
# Usage: sh code/muse_bulgeskyflat/run_gated.sh <script.py> [args...]
# Starts only while 1-min load < 40; never at >= 48 (refuses >= 40: wait).
L1=$(cut -d' ' -f1 /proc/loadavg)
echo "load1=$L1 at $(date -u +%FT%TZ)" >&2
ok=$(awk -v l="$L1" 'BEGIN{print (l<40)?1:0}')
if [ "$ok" != "1" ]; then
  echo "LOAD GATE: $L1 >= 40, not starting (never start at >=48)" >&2
  exit 99
fi
cd "$(dirname "$0")/../.." || exit 1
exec nice -n 19 ionice -c3 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  .venv/bin/python "$@"
