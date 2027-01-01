#!/bin/bash
# muse_1061psfspatial pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 ionice -c3, single-threaded numeric env. Run from the project root.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_1061psfspatial/gated_run.py .venv/bin/python"
$G code/muse_1061psfspatial/01_inventory.py
$G code/muse_1061psfspatial/02_build_slim.py
$G code/muse_1061psfspatial/03_measure.py
$G code/muse_1061psfspatial/04_figures.py
$G code/muse_1061psfspatial/05_summary.py
echo "ALL_DONE: outputs in work/muse_1061psfspatial; draft in skydex/muse_1061psfspatial"
