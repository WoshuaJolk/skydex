#!/bin/bash
# muse_eclipticbrightflux pipeline (see RULES.md + Amendment A1 in the bundle).
# Each step gated: launched only while 1-min load < 40 (never at >= 48),
# 1 worker, nice -n 19 (ionice -c3 on Linux), single-threaded numeric env.
# Run from the project root:  sh code/muse_eclipticbrightflux/run_all.sh
set -e
cd "$(dirname "$0")/../.."
G=".venv/bin/python code/muse_eclipticbrightflux/gated_run.py .venv/bin/python"
$G code/muse_eclipticbrightflux/00_audit.py
$G code/muse_eclipticbrightflux/00b_gaia_extra.py
$G code/muse_eclipticbrightflux/01_match.py
$G code/muse_eclipticbrightflux/02_predict.py
$G code/muse_eclipticbrightflux/02b_control_clean.py
$G code/muse_eclipticbrightflux/03_summary.py
$G code/muse_eclipticbrightflux/04_pixel.py
$G code/muse_eclipticbrightflux/05_figures.py
$G code/muse_eclipticbrightflux/06_entry.py
echo "ALL_DONE: outputs in work/muse_eclipticbrightflux; draft in skydex/muse_eclipticbrightflux"
