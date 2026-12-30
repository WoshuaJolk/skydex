#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python lamrv.py > speed2012.txt; python fit1.py > fit1.txt; python orb.py > orb.txt; python plant.py > plant.txt; python last.py > last.txt
python blue.py > blue.txt; python break.py > break.txt; python platecorr.py > platecorr.txt
