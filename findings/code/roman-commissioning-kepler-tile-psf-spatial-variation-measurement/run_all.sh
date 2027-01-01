#!/bin/bash
# muse_keplerpsfspatial pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 ionice -c3, single-threaded numeric env. Run from the project root.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_keplerpsfspatial/gated_run.py .venv/bin/python"
$G code/muse_keplerpsfspatial/01_audit.py
$G code/muse_keplerpsfspatial/00_fetch_slim.py
$G code/muse_keplerpsfspatial/02_measure.py
$G code/muse_keplerpsfspatial/03_figures.py
$G code/muse_keplerpsfspatial/04_summary.py
echo "ALL_DONE: outputs in work/muse_keplerpsfspatial; draft in skydex/muse_keplerpsfspatial"
