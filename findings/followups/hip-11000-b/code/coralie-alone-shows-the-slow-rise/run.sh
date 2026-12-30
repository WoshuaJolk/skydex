#!/bin/bash
# numpy, scipy, pandas, requests; about eight minutes on eight cores
export OPENBLAS_NUM_THREADS=1
python3 zpan.py > zpan.txt; python3 slope.py > slope.txt; python3 ordinary.py > ordinary.txt; python3 orb.py > orb.txt
for m in free tied; do python3 mc.py $m > mc_$m.txt; python3 mc2.py $m > mc2_$m.txt; done
python3 fc.py > fc.txt; python3 pts.py
