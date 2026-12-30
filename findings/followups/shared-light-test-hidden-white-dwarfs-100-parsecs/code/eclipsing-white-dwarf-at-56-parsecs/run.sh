#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 screen.py > screen.txt
for s in asas21 tdip fit pix tr temp last sky21; do python3 $s.py > $s.txt; done
for f in e t; do cut -d, -f1,2 p_$f.csv > pl_$f.csv; done
