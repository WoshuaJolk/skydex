#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for s in joint alone pair spk wd; do python $s.py > $s.txt; done
python pts.py
