#!/bin/bash
# after fetch.sh; a few minutes
export OPENBLAS_NUM_THREADS=1
python3 spd.py > spd.txt; python3 lcs.py > lcs.txt; python3 gls.py > gls.txt; python3 wob.py > wob.txt
for m in ecc plant phase fap; do python3 ctl.py $m > c_$m.txt & done; wait
python3 dur.py > dur.txt
for s in 1 2 3 4 5 6; do python3 shape.py $s 3000 & done; wait
(for x in 1 1.035 1.15; do python3 shp2.py $x; done) > shape.txt
python3 pts.py > pts.txt
