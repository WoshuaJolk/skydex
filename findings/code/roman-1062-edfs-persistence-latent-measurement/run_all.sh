#!/bin/bash
# run_all.sh — full pipeline for the 1062 (EDFS) persistence measurement.
# Every compute step runs behind the load gate (<27; wait >=40; never >=48),
# under nice -n 19 ionice -c3 with single-threaded numeric libraries.
# Idempotent: 02_measure resumes from measurements.csv.
set -eu
cd the project root
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=".venv/bin/python"
gate() {
  while true; do
    L=$(cut -d' ' -f1 /proc/loadavg)
    if awk "BEGIN{exit !($L >= 48)}"; then echo "load $L >= 48, aborting" >&2; exit 1; fi
    if awk "BEGIN{exit !($L < 27)}"; then break; fi
    echo "gate: load $L >= 27, waiting"; sleep 60
  done
}
run() { gate; echo "== $*"; nice -n 19 ionice -c3 "$@"; }

run $PY code/muse_edfpersistence/00_pairs_check.py            # pairs + far-lag structure (exposure table only)
run $PY code/muse_edfpersistence/01_select.py                 # targets, flags, positive controls (cached L4 cats)
gate; echo "== 02_measure (long: ~864 L2 range reads, resumable)"
nice -n 19 ionice -c3 $PY code/muse_edfpersistence/02_measure.py
run $PY code/muse_edfpersistence/03_fit.py                    # frozen fits + gates G1-G5
run $PY code/muse_edfpersistence/04_extra.py                  # supplementary tables
run $PY code/muse_edfpersistence/05_fig.py                    # figures (not viewed by agent)
echo "ALL STEPS DONE"
