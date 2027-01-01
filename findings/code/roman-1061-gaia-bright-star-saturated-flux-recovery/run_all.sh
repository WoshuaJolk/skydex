#!/bin/sh
# muse_1061brightflux pipeline, run from project root. 1 worker.
# Gates (task prompt, overrides older house values): start a worker only while
# 1-min load < 40, NEVER at >=48. Rechecked before every step.
set -e
cd "$(dirname "$0")/../.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
PY=${PY:-.venv/bin/python}
gate() {
  if [ -f /proc/loadavg ]; then L=$(cut -d' ' -f1 /proc/loadavg); else L=$(sysctl -n vm.loadavg | awk '{print $2}'); fi
  echo "load gate: 1-min load=$L (start <40, never >=48)"
  OK=$(awk -v l="$L" 'BEGIN{print (l<40)}')
  if [ "$OK" != "1" ]; then echo "load gate hold: $L" >&2; exit 3; fi
}
run() { gate; echo "=== $1 load=$( [ -f /proc/loadavg ] && cut -d' ' -f1 /proc/loadavg || sysctl -n vm.loadavg | awk '{print $2}' )"; nice -n 19 $PY "$1"; }
run code/muse_1061brightflux/00_audit.py
run code/muse_1061brightflux/01_wcs_sample.py
run code/muse_1061brightflux/02_gaia.py
run code/muse_1061brightflux/03_wcs_all.py
run code/muse_1061brightflux/04_gaia_cats.py
run code/muse_1061brightflux/05_plantedtest.py
run code/muse_1061brightflux/06_law_select.py
run code/muse_1061brightflux/07_l2measure.py
run code/muse_1061brightflux/08_analysis.py
run code/muse_1061brightflux/09_gates_disposition.py
run code/muse_1061brightflux/10_figs_entry.py
run code/muse_1061brightflux/11_make_entry.py
echo "ALL DONE"
