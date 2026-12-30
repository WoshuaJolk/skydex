#!/bin/bash
# ben = Gaia DR4 3128293958949443328, tyc2 = TYC 1179-1576-1
export OPENBLAS_NUM_THREADS=1
for s in zp two period pred plate; do python $s.py > $s.txt; done
