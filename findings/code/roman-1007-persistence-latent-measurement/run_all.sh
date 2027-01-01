#!/bin/sh
# 1007 persistence (program 1007 only) -- commands in order. Each step is a single
# worker launched through gated_run.py (waits while 1-min load >= 40, never starts >= 48).
set -e
cd "$(dirname "$0")/../.."
run() {
  .venv/bin/python code/muse_1007persistence/gated_run.py .venv/bin/python "$1"
}
run code/muse_1007persistence/01_inventory.py
run code/muse_1007persistence/02_select.py
run code/muse_1007persistence/03_measure.py
run code/muse_1007persistence/03b_planted.py
run code/muse_1007persistence/04_fit.py
run code/muse_1007persistence/05_outliers.py
run code/muse_1007persistence/06_fig.py
run code/muse_1007persistence/07_entry.py
