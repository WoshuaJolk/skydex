#!/bin/bash
# post_measure.sh — wait for the running 02_measure worker to finish, then run the
# downstream steps (03_fit, 04_extra, 05_fig, 07_bundle) behind the load gate.
set -u
cd the project root
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
W=work/muse_edfpersistence
PID=${1:-21426}
while kill -0 "$PID" 2>/dev/null; do sleep 60; done
echo "02_measure worker $PID exited at $(date -u +%FT%TZ)"
if ! grep -q "^DONE" $W/02_measure.log; then
  echo "WARNING: 02_measure.log does not end with DONE — check for failures" >&2
fi
gate() {
  while true; do
    L=$(cut -d' ' -f1 /proc/loadavg)
    if awk "BEGIN{exit !($L >= 48)}"; then echo "load $L >= 48, aborting" >&2; exit 1; fi
    if awk "BEGIN{exit !($L < 27)}"; then break; fi
    echo "gate: load $L >= 27, waiting"; sleep 60
  done
}
for step in 03_fit 04_extra 05_fig 07_bundle; do
  gate
  echo "== $step at $(date -u +%FT%TZ), load $(cut -d' ' -f1 /proc/loadavg)"
  nice -n 19 ionice -c3 .venv/bin/python code/muse_edfpersistence/$step.py >> $W/post_measure.log 2>&1 || echo "$step FAILED rc=$?" >&2
done
echo "post-measure chain complete at $(date -u +%FT%TZ)"
