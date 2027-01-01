#!/bin/bash
# muse_1043bf pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 ionice -c3, single-threaded numeric env. Run from the project root on kurn.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_1043bf/gated_run.py .venv/bin/python"
$G code/muse_1043bf/01_audit.py
$G code/muse_1043bf/02_build1043.py
$G code/muse_1043bf/03_measure.py
$G code/muse_1043bf/04_pixels.py
$G code/muse_1043bf/05_figures.py
$G code/muse_1043bf/06_summary.py
echo "ALL_DONE: outputs in work/muse_1043bf; draft in skydex/muse_1043bf"
