#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python fit1.py > fit1.txt; python bend.py > bend.txt; python real.py > real.txt; python final.py > final.txt
python planted.py 45 > planted45.txt; python planted.py 60 > planted60.txt; python flag.py > flag.txt
