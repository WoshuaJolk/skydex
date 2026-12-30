#!/bin/sh
# run after fetch.sh (about 25 minutes on one core)
set -e
export OPENBLAS_NUM_THREADS=1
python3 speeds.py
python3 ir.py > ir.txt
python3 null.py > null.txt
for d in entry dace; do for s in 11 12 13 14; do python3 two.py $d all $s 6500; done; done > chains.txt
for a in 45 90 135 180 225 270 315; do python3 two.py entry all 1 3000 $a; done >> chains.txt
for d in entry dace; do for m in .08 .09 .10 .12 .15; do FIXM=$m python3 two.py $d all 21 2500; done; done >> chains.txt
for s in 1 2; do python3 post.py cap entry 200 .45 $s 3000; python3 post.py open entry 10000 .95 $s 3000; done
python3 sum.py > sum.txt
