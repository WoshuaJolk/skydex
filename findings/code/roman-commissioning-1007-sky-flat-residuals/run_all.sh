#!/bin/sh
# muse_1007skyflat run_all.sh - commands in order (RULES.md deliverables).
# Each compute step is gated by run_gated.sh (load < 40, never >= 48,
# nice -n 19 ionice -c3, thread vars = 1, 1 worker).
set -e
cd "$(dirname "$0")/../.." || exit 1
echo "== 01_manifest"; sh code/muse_1007skyflat/run_gated.sh code/muse_1007skyflat/01_manifest.py
echo "== 02_measure (L2 range reads only)"; sh code/muse_1007skyflat/run_gated.sh code/muse_1007skyflat/02_measure.py
echo "== 03_analyze (frozen statistics + controls)"; sh code/muse_1007skyflat/run_gated.sh code/muse_1007skyflat/03_analyze.py
echo "== 04_planted (injection recovery)"; sh code/muse_1007skyflat/run_gated.sh code/muse_1007skyflat/04_planted.py
echo "== 07_pixelcheck (finalist pixel verification)"; sh code/muse_1007skyflat/run_gated.sh code/muse_1007skyflat/07_pixelcheck.py
echo "== 05_figs"; sh code/muse_1007skyflat/run_gated.sh code/muse_1007skyflat/05_figs.py
echo "== 06_make_entry"; sh code/muse_1007skyflat/run_gated.sh code/muse_1007skyflat/06_make_entry.py
echo "run_all done"
