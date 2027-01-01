#!/bin/bash
# muse_kepbf pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 ionice -c3, single-threaded numeric env. Run from the project root on kurn.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_kepbf/gated_run.py .venv/bin/python"
$G code/muse_kepbf/01_audit.py
$G code/muse_kepbf/02_build1087.py
$G code/muse_kepbf/03_measure.py
$G code/muse_kepbf/04_pixels.py
$G code/muse_kepbf/05_figures.py
$G code/muse_kepbf/06_summary.py
echo "ALL_DONE: outputs in work/muse_kepbf; draft in skydex/muse_kepbf"
