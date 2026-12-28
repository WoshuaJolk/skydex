#!/bin/sh
# about 3 minutes in total on 10 cores
set -e
export OPENBLAS_NUM_THREADS=1
for s in var var2 a3test hiptest hip2 geo; do python3 -W ignore $s.py > $s.txt; done
python3 plotdata.py
