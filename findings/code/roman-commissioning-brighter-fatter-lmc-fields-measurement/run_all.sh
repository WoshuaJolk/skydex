#!/bin/bash
# muse_lmcbf pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 ionice -c3, single-threaded numeric env. Run from project root on kurn.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_lmcbf/gated_run.py .venv/bin/python"
$G code/muse_lmcbf/01_audit.py
$G code/muse_lmcbf/02_build_slim.py
$G code/muse_lmcbf/03_measure.py
$G code/muse_lmcbf/04_pixels.py
$G code/muse_lmcbf/05_figures.py
$G code/muse_lmcbf/06_summary.py
echo "ALL_DONE: outputs in work/muse_lmcbf; draft in skydex/muse_lmcbf"
