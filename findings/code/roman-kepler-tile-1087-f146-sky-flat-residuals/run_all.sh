#!/bin/sh
# muse_kepskyflat run_all - commands in order (RULES.md). Each compute step gated (load<40, never>=48, 1 worker).
set -e
cd "$(dirname "$0")/../.." || exit 1
echo "== 01_manifest"; sh code/muse_kepskyflat/run_gated.sh code/muse_kepskyflat/01_manifest.py
echo "== 00_pilot"; sh code/muse_kepskyflat/run_gated.sh code/muse_kepskyflat/00_pilot.py
echo "== 02_measure"; sh code/muse_kepskyflat/run_gated.sh code/muse_kepskyflat/02_measure.py
echo "== 03_analyze"; sh code/muse_kepskyflat/run_gated.sh code/muse_kepskyflat/03_analyze.py
echo "== 04_planted"; sh code/muse_kepskyflat/run_gated.sh code/muse_kepskyflat/04_planted.py
echo "== 07_pixelcheck"; sh code/muse_kepskyflat/run_gated.sh code/muse_kepskyflat/07_pixelcheck.py
echo "== 05_figs"; sh code/muse_kepskyflat/run_gated.sh code/muse_kepskyflat/05_figs.py
echo "== 06_make_entry"; sh code/muse_kepskyflat/run_gated.sh code/muse_kepskyflat/06_make_entry.py
echo "run_all done; view figures before staging"
