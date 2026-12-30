#!/bin/sh
# run after fetch.sh (about 10 minutes on one core)
set -e
export OPENBLAS_NUM_THREADS=1
python3 speeds.py
python3 keck.py > keck.txt
for s in 11 12 13; do python3 two.py teklu all $s 7000; done > two2.txt
python3 two.py cls all 11 7000 >> two2.txt
for a in 45 90 180 270 315; do python3 two.py teklu all 1 2500 $a; done >> two2.txt
for s in 1 2; do python3 post.py cap teklu 300 .45 $s 5000; python3 post.py cls cls 10000 .95 $s 5000; done
python3 post.py cap75 teklu 300 .75 1 5000
for s in 1 2 3; do python3 post.py open teklu 10000 .95 $s 5000; done
python3 sum.py > sum.txt
