#!/bin/sh
# LMC persistence (programs 1006/1018) — commands in order. Each step is a single
# worker launched through run_gated.sh (waits while 1-min load >= 40, never starts >= 48).
set -e
cd the project root
sh code/muse_lmcpersistence/run_gated.sh inventory code/muse_lmcpersistence/01_inventory.py
sh code/muse_lmcpersistence/run_gated.sh select code/muse_lmcpersistence/02_select.py
sh code/muse_lmcpersistence/run_gated.sh measure code/muse_lmcpersistence/03_measure.py
sh code/muse_lmcpersistence/run_gated.sh planted code/muse_lmcpersistence/03b_planted.py
sh code/muse_lmcpersistence/run_gated.sh fit code/muse_lmcpersistence/04_fit.py
sh code/muse_lmcpersistence/run_gated.sh bracket code/muse_lmcpersistence/04b_bracket.py
sh code/muse_lmcpersistence/run_gated.sh outliers code/muse_lmcpersistence/05_outliers.py
sh code/muse_lmcpersistence/run_gated.sh fig code/muse_lmcpersistence/06_fig.py
sh code/muse_lmcpersistence/run_gated.sh entry code/muse_lmcpersistence/07_entry.py
