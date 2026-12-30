#!/bin/sh
# run after fetch.sh (about 10 minutes on one core)
set -e
export OPENBLAS_NUM_THREADS=1
python3 gnull.py > gnull.txt
for s in 1 2 3 4; do python3 post.py g $s 9000; done
python3 odds.py > odds.txt
python3 peers2.py > peers2.txt
python3 hosts.py > hosts.txt
python3 plant.py > plant.txt
python3 fore.py > fore.txt
