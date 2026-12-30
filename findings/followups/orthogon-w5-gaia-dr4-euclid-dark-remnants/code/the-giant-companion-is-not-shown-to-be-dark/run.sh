#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for s in zp giant smclip small; do python $s.py > $s.txt; done
