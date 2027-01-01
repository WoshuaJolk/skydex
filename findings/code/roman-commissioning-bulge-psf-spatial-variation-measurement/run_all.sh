#!/bin/bash
# muse_bulgepsfspatial pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker, nice -n 19
# (ionice -c3 where available), single-threaded numeric env. From project root.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_bulgepsfspatial/gated_run.py .venv/bin/python"
$G code/muse_bulgepsfspatial/01_fetch.py
$G code/muse_bulgepsfspatial/02_measure.py
$G code/muse_bulgepsfspatial/03_figures.py
$G code/muse_bulgepsfspatial/04_summary.py
echo "ALL_DONE: outputs in work/muse_bulgepsfspatial; draft in skydex/muse_bulgepsfspatial"
