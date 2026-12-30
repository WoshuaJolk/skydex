#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 swing.py > swing.txt
python3 limits.py > limits.txt
for i in tic-161663730-01 tic-115551601-01; do python3 deep.py $i; done > deep.txt
