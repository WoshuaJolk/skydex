#!/bin/bash
# muse_nonlindeep pipeline (see RULES.md in the bundle). Each step gated:
# launched only while 1-min load < 40 (never at >= 48), 1 worker,
# nice -n 19 ionice -c3, single-threaded numeric env. Run from the project root on kurn.
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_nonlindeep/gated_run.py .venv/bin/python"
$G code/muse_nonlindeep/00_audit.py
$G code/muse_nonlindeep/01_build.py
$G code/muse_nonlindeep/02_measure.py
$G code/muse_nonlindeep/02b_diag.py
$G code/muse_nonlindeep/03_figs.py
$G code/muse_nonlindeep/04_entry.py
echo "ALL_DONE: outputs in work/muse_nonlindeep; draft in skydex/muse_nonlindeep"
