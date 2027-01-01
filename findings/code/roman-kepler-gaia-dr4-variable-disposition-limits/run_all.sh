#!/bin/sh
# muse_kepvar4 sequential chain. 1 worker. Gate load<35 before EACH step.
# Note: 02_tap_tiles/02b_bytables are resumable (cached CSVs reused).
set -e
cd "$(dirname "$0")/../.."
gate() { l=$(cut -d' ' -f1 /proc/loadavg); awk "BEGIN{exit !($l < 35)}" || { echo "load $l >=35; not starting $1"; exit 1; }; }
run() { gate "$1"; echo "=== $1 $(date -u +%FT%TZ) load=$(cut -d' ' -f1 /proc/loadavg)"; shift; nice -n 19 ionice -c3 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 .venv/bin/python "$@"; }
run 00_stepzero code/muse_kepvar4/00_stepzero.py
run 01_canary code/muse_kepvar4/01_canary.py
run 02_tiles code/muse_kepvar4/02_tap_tiles.py
run 03_match code/muse_kepvar4/03_match.py
run skydex code/skydex/match.py --csv work/muse_kepvar4/results/skydex_in.csv --ra-col ra --dec-col dec --id-col source_id --radius 5 --out work/muse_kepvar4/results/skydex_out.csv
run 02b_bytables code/muse_kepvar4/02b_bytables.py
run 04_v1_uncorr code/muse_kepvar4/04_v1.py
run 09_offset_points code/muse_kepvar4/09_offset_check.py
run 09c_offsets code/muse_kepvar4/09c_debug2.py
run 04c_v1final code/muse_kepvar4/04c_v1final.py
run 05_disposition code/muse_kepvar4/05_disposition.py
run 07_l4check code/muse_kepvar4/07_l4check.py
run 10_examine code/muse_kepvar4/10_examine_top.py
run 11_v2points code/muse_kepvar4/11_v2points.py
run 06_fig code/muse_kepvar4/06_fig.py
run 08_entry code/muse_kepvar4/08_make_entry.py
echo DONE
