#!/bin/sh
# M13 persistence (program 1055 F146 stare) — commands in order. Each step is a
# single worker launched through run_gated.sh (waits while 1-min load >= 40,
# never starts at >= 48).
set -e
cd the project root
sh code/muse_m13persistence/run_gated.sh inventory code/muse_m13persistence/01_inventory.py
sh code/muse_m13persistence/run_gated.sh select code/muse_m13persistence/02_select.py
sh code/muse_m13persistence/run_gated.sh measure code/muse_m13persistence/03_measure.py
sh code/muse_m13persistence/run_gated.sh planted code/muse_m13persistence/03b_planted.py
sh code/muse_m13persistence/run_gated.sh fit code/muse_m13persistence/04_fit.py
sh code/muse_m13persistence/run_gated.sh bracket code/muse_m13persistence/04b_bracket.py
sh code/muse_m13persistence/run_gated.sh outliers code/muse_m13persistence/05_outliers.py
sh code/muse_m13persistence/run_gated.sh fig code/muse_m13persistence/06_fig.py
sh code/muse_m13persistence/run_gated.sh entry code/muse_m13persistence/07_entry.py
