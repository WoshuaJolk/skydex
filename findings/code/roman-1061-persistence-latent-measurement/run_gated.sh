#!/bin/sh
set -e
cd "$(dirname "$0")/../.." || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=.venv/bin/python
gate() {
  while :; do
    L=$(cut -d" " -f1 /proc/loadavg)
    OK=$(python3 -c "import sys; l=float(sys.argv[1]); print(1 if l<40 else 0)" "$L")
    if [ "$OK" = "1" ]; then break; fi
    echo "GATE WAIT load $L" >&2; sleep 15
  done
  L=$(cut -d" " -f1 /proc/loadavg)
  BAD=$(python3 -c "import sys; l=float(sys.argv[1]); print(1 if l>=48 else 0)" "$L")
  if [ "$BAD" = "1" ]; then echo "REFUSE load $L >=48" >&2; exit 1; fi
}
run() { gate; echo "STEP $1 load=$(cut -d" " -f1 /proc/loadavg)"; nice -n 19 ionice -c3 "$PY" "$1"; }
run code/muse_1061persistence/01_inventory.py
run code/muse_1061persistence/02_select.py
run code/muse_1061persistence/03_measure.py
run code/muse_1061persistence/03b_planted.py
run code/muse_1061persistence/03c_planted.py
run code/muse_1061persistence/04_bracket.py
run code/muse_1061persistence/05_outliers.py
run code/muse_1061persistence/06_fig.py
run code/muse_1061persistence/07_entry.py
echo DONE
