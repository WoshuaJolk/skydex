#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for s in fit1 cal past walk kinds; do python $s.py > $s.txt; done
python pts.py
