#!/bin/bash
# muse_1026psfspatial pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker, nice -n 19
# (ionice -c3 where available), single-threaded numeric env. From project root.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_1026psfspatial/gated_run.py .venv/bin/python"
$G code/muse_1026psfspatial/01_fetch.py
$G code/muse_1026psfspatial/02_measure.py
$G code/muse_1026psfspatial/03_figures.py
$G code/muse_1026psfspatial/04_summary.py
echo "ALL_DONE: outputs in work/muse_1026psfspatial; draft in skydex/muse_1026psfspatial"
