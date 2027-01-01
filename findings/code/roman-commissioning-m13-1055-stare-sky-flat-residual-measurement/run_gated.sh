#!/bin/sh
# gated single-worker launcher for muse_m13skyflat (RULES machine discipline).
# Usage: sh code/muse_m13skyflat/run_gated.sh <script.py> [args...]
# Waits while 1-min load >= 40; never starts at load >= 48. Polls every 30 s, max 240 polls.
cd "$(dirname "$0")/../.." || exit 1
n=0
while :; do
  L1=$(cut -d" " -f1 /proc/loadavg)
  ok=$(awk -v l="$L1" "BEGIN{print (l<40)?1:0}")
  if [ "$ok" = "1" ]; then break; fi
  n=$((n+1))
  if [ "$n" -gt 240 ]; then echo "LOAD GATE: $L1 still >=40 after 240 polls, not starting" >&2; exit 99; fi
  echo "load gate: load1=$L1 >=40, waiting (poll $n) $(date -u +%FT%TZ)" >&2
  sleep 30
done
echo "load1=$L1 at $(date -u +%FT%TZ)" >&2
exec nice -n 19 ionice -c3 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
  .venv/bin/python "$@"
