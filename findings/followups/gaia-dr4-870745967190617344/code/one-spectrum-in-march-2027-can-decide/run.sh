#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for s in lamrv pp why; do python $s.py > $s.txt; done
