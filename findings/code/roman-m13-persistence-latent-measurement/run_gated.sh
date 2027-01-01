#!/bin/sh
# usage: sh run_gated.sh <log-marker> <python-script> [args...]
# Waits while 1-min load >= 40, never starts at >= 48. Single worker.
set -e
MARKER=$1; shift
cd the project root
while :; do
  L=$(cut -d" " -f1 /proc/loadavg 2>/dev/null || uptime | awk -F"load average[s]?: *" "{print \$2}" | cut -d, -f1)
  L1=$(echo "$L" | awk "{print int(\$1)}")
  if [ "$L1" -lt 40 ]; then break; fi
  echo "gate wait load=$L $(date -u +%H:%M:%S)" >> work/muse_m13persistence/gate.log
  sleep 20
done
echo "launch load=$L $(date -u +%H:%M:%S) $*" >> work/muse_m13persistence/gate.log
exec nice -n 19 ionice -c3 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 .venv/bin/python "$@"
