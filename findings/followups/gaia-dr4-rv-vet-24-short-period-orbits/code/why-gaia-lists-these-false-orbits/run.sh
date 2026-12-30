#!/bin/bash
# after fetch.sh; about 5 minutes on 9 cores
export OPENBLAS_NUM_THREADS=1
python3 eso.py > eso.txt; python3 grd.py > grd.txt; python3 cause.py > cause.txt; python3 long.py > long.txt; python3 alias.py > alias.txt; python3 rvs.py > rvs.txt; python3 pts.py > pts.txt
