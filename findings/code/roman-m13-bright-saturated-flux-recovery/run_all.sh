#!/bin/sh
set -e
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
P=.venv/bin/python
L=$(cut -d" " -f1 /proc/loadavg); awk "BEGIN{exit !($L<40)}" || { echo "load gate fail $L (start only below 40)"; exit 1; }
nice -n 19 ionice -c3 $P code/muse_m13brightflux/gated_run.py $P code/muse_m13brightflux/00_audit.py
nice -n 19 ionice -c3 $P code/muse_m13brightflux/gated_run.py $P code/muse_m13brightflux/01_catalogue.py
nice -n 19 ionice -c3 $P code/muse_m13brightflux/gated_run.py $P code/muse_m13brightflux/02_stamps.py
nice -n 19 ionice -c3 $P code/muse_m13brightflux/gated_run.py $P code/muse_m13brightflux/03_unknowns.py
nice -n 19 ionice -c3 $P code/muse_m13brightflux/gated_run.py $P code/muse_m13brightflux/04_simbad_skydex.py
nice -n 19 ionice -c3 $P code/muse_m13brightflux/gated_run.py $P code/skydex/match.py --csv work/muse_m13brightflux/results/unknowns_all.csv --id-col unk_rank --radius 10 --out work/muse_m13brightflux/results/skydex_matches.csv
nice -n 19 ionice -c3 $P code/muse_m13brightflux/gated_run.py $P code/muse_m13brightflux/05_figs.py
nice -n 19 ionice -c3 $P code/muse_m13brightflux/gated_run.py $P code/muse_m13brightflux/06_build_entry.py
