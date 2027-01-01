#!/bin/sh
# Ecliptic persistence (programs 1020/1083) — commands in order. Each step is a single
# worker launched through run_gated.sh (waits while 1-min load >= 40, never starts >= 48).
set -e
cd "$(dirname "$0")/../.."
sh code/muse_eclipticpersistence/run_gated.sh code/muse_eclipticpersistence/01_inventory.py
sh code/muse_eclipticpersistence/run_gated.sh code/muse_eclipticpersistence/02_select.py
sh code/muse_eclipticpersistence/run_gated.sh code/muse_eclipticpersistence/03_measure.py
sh code/muse_eclipticpersistence/run_gated.sh code/muse_eclipticpersistence/03b_planted.py
sh code/muse_eclipticpersistence/run_gated.sh code/muse_eclipticpersistence/04_fit.py
sh code/muse_eclipticpersistence/run_gated.sh code/muse_eclipticpersistence/05_outliers.py
sh code/muse_eclipticpersistence/run_gated.sh code/muse_eclipticpersistence/06_fig.py
sh code/muse_eclipticpersistence/run_gated.sh code/muse_eclipticpersistence/07_entry.py
