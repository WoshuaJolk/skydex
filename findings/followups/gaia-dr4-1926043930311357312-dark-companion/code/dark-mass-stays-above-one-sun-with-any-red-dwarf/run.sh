#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
for s in 1 2 3 4; do python3 orb.py $s 3000; done > orb.txt
python3 scen.py > scen.txt
python3 ctl.py > ctl.txt
