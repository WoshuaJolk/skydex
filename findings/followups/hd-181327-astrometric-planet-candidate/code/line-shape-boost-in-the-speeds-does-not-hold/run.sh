#!/bin/bash
# after fetch.sh; about 5 minutes on 8 cores
export OPENBLAS_NUM_THREADS=1
python3 red.py > red.txt
for h in g h; do for s in 1 2 3; do python3 post.py $h $s 25000 & done; done > post.txt; wait
for h in g h; do python3 odds.py $h; done > odds.txt
for h in g h; do for m in plain shape; do for s in 1 2; do python3 ctl.py $h $m $s 150 & done; done; done; wait
for m in plain shape; do python3 ctl.py h $m 3 150 & for s in 1 2 3; do python3 ctl3.py h $m $s 130 & done; done; wait
for i in 1 2 3 4 5 6; do python3 many.py h $i 65 & done; wait
python3 sum.py > sum.txt
for h in g h; do python3 slope.py $h; done > slope.txt; python3 dilute.py > dilute.txt; python3 rv.py > rv.txt
for c in none feros n20 n40 n60; do python3 fut.py $c; done > fut.txt; python3 pts.py > pts.txt
