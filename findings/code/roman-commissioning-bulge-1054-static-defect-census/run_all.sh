#!/bin/bash
# muse_bulgehotpixels pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker, nice -n 19
# (ionice -c3 where available), single-threaded numeric env. From project root.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_bulgehotpixels/gated_run.py .venv/bin/python"
$G code/muse_bulgehotpixels/00_inventory.py
$G code/muse_bulgehotpixels/01_census.py
$G code/muse_bulgehotpixels/02_planted.py
$G code/muse_bulgehotpixels/03_analyze.py
$G code/muse_bulgehotpixels/04_catalogue.py
$G code/muse_bulgehotpixels/05_figures.py
$G code/muse_bulgehotpixels/06_entry.py
echo "ALL_DONE: outputs in work/muse_bulgehotpixels; draft in skydex/muse_bulgehotpixels"
