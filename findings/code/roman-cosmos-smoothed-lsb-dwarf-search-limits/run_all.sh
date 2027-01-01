#!/bin/sh
set -e
cd "$(dirname "$0")/../.."
# muse_cosmodwarf (wave-11): smoothed LSB dwarf search in COSMOS (1049).
# Tile slice partitions footprint.csv (398 cells, indices 0..398) in order;
# 02_tile.py is resumable per cell (completed parts are skipped).
.venv/bin/python code/muse_cosmodwarf/01_inventory.py
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/02_tile.py 0 398
.venv/bin/python code/muse_cosmodwarf/03_aggregate.py
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/05_secondfilter.py
.venv/bin/python code/muse_cosmodwarf/05b_adjudicate.py
.venv/bin/python code/muse_cosmodwarf/06_checks.py
.venv/bin/python code/muse_cosmodwarf/10_unique.py
.venv/bin/python code/muse_cosmodwarf/11_adjudicate_final.py
.venv/bin/python code/muse_cosmodwarf/07_figs.py
sh code/muse_cosmodwarf/gated.sh code/muse_cosmodwarf/08_inject.py
.venv/bin/python code/muse_cosmodwarf/09_make_entry.py
