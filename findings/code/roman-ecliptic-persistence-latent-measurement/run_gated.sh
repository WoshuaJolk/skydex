#!/bin/sh
# usage: sh run_gated.sh <python-script> [args...]
# Waits while 1-min load >= 40, never starts at >= 48. Single worker.
set -e
cd "$(dirname "$0")/../.."
while :; do
  L=$(cut -d" " -f1 /proc/loadavg 2>/dev/null || uptime | sed 's/,/ /g' | awk -F"load averages?: *" "{print \$2}" | awk "{print \$1}")
  LI=$(echo "$L" | awk "{print int(\$1)}")
  if [ "$LI" -lt 40 ]; then break; fi
  echo "gate wait load=$L $(date -u +%H:%M:%S)" >> work/muse_eclipticpersistence/gate.log
  sleep 20
done
echo "launch load=$L $(date -u +%H:%M:%S) $*" >> work/muse_eclipticpersistence/gate.log
if command -v ionice >/dev/null 2>&1; then
  exec nice -n 19 ionice -c3 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 .venv/bin/python "$@"
else
  exec nice -n 19 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 .venv/bin/python "$@"
fi
