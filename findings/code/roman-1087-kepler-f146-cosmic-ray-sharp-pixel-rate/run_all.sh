#!/bin/sh
# muse_kepcosmic rebuild in order. Census/catrows gate each file on 1-min load
# (exit 3 at load>=40; rerun resumes from saved npz/csv). 1 worker at a time.
set -e
P=.venv/bin/python
$P code/muse_kepcosmic/00_inventory.py
$P code/muse_kepcosmic/03_pilot.py
$P code/muse_kepcosmic/07_planted.py
$P code/muse_kepcosmic/11_census.py
$P code/muse_kepcosmic/12_analyze.py
$P code/muse_kepcosmic/13_catrows.py
$P code/muse_kepcosmic/15_figs.py
$P code/muse_kepcosmic/16_make_entry.py
