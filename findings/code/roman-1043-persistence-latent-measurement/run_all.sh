#!/bin/sh
# Program 1043 persistence (main pointing) — commands in order. Each step is a
# single worker launched through run_gated.sh (wait while 1-min load >= 40,
# never start at >= 48).
set -e
cd the project root
sh code/muse_1043persistence/run_gated.sh inventory code/muse_1043persistence/00_inventory.py
sh code/muse_1043persistence/run_gated.sh disp00b code/muse_1043persistence/00b_displacements.py
sh code/muse_1043persistence/run_gated.sh longpairs code/muse_1043persistence/00c_longpairs.py
sh code/muse_1043persistence/run_gated.sh tiletimes code/muse_1043persistence/00d_tiletimes.py
sh code/muse_1043persistence/run_gated.sh select code/muse_1043persistence/02_select.py
sh code/muse_1043persistence/run_gated.sh planted code/muse_1043persistence/03b_planted.py
sh code/muse_1043persistence/run_gated.sh measure code/muse_1043persistence/03_measure.py
sh code/muse_1043persistence/run_gated.sh fit code/muse_1043persistence/04_fit.py
sh code/muse_1043persistence/run_gated.sh outliers code/muse_1043persistence/05_outliers.py
sh code/muse_1043persistence/run_gated.sh fig code/muse_1043persistence/06_fig.py
sh code/muse_1043persistence/run_gated.sh entry code/muse_1043persistence/07_entry.py
