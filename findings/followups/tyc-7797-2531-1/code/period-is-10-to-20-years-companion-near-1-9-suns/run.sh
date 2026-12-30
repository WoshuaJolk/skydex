#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for s in cal fit1 old check; do python $s.py > $s.txt; done
