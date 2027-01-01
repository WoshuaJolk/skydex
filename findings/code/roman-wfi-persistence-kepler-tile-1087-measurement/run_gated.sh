#!/bin/sh
# Single-worker gated runner: wait while 1-min load >=40, never start a step at >=48.
set -e
cd "$(dirname "$0")/../.." || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=.venv/bin/python
gate() {
  while :; do
    L=$(cut -d' ' -f1 /proc/loadavg)
    OK=$(python3 -c "import sys; l=float(sys.argv[1]); print(1 if l<40 else 0)" "$L")
    if [ "$OK" = "1" ]; then break; fi
    echo "GATE WAIT load $L" >&2; sleep 15
  done
  L=$(cut -d' ' -f1 /proc/loadavg)
  BAD=$(python3 -c "import sys; l=float(sys.argv[1]); print(1 if l>=48 else 0)" "$L")
  if [ "$BAD" = "1" ]; then echo "REFUSE load $L >=48" >&2; exit 1; fi
}
run() { gate; echo "STEP $1 load=$(cut -d' ' -f1 /proc/loadavg)"; nice -n 19 ionice -c3 "$PY" "$1"; }
run code/muse_keppersistence/01_inventory.py
run code/muse_keppersistence/02_select.py
run code/muse_keppersistence/03_measure.py
run code/muse_keppersistence/03b_planted.py
run code/muse_keppersistence/04_bracket.py
run code/muse_keppersistence/05_outliers.py
run code/muse_keppersistence/06_fig.py
run code/muse_keppersistence/07_entry.py
echo DONE
