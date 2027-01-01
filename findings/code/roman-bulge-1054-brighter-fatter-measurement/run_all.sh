#!/bin/bash
# muse_bulgebf pipeline (see RULES.md). Each step gated: launched only while
# 1-min load < 40 (never at >= 48), 1 worker, nice -n 19 ionice -c3,
# single-threaded numeric env. Run from the project root on kurn.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_bulgebf/gated_run.py .venv/bin/python"
$G code/muse_bulgebf/01_audit.py
$G code/muse_bulgebf/02_build1054.py
$G code/muse_bulgebf/03_measure.py
$G code/muse_bulgebf/04_pixels.py
$G code/muse_bulgebf/05_figures.py
$G code/muse_bulgebf/06_summary.py
echo "ALL_DONE: outputs in work/muse_bulgebf; draft in skydex/muse_bulgebf"
