#!/bin/bash
# numpy, scipy, astropy, requests; about five minutes on eight cores
export OPENBLAS_NUM_THREADS=1
for s in rvs fitrv act joint post extra; do python3 $s.py > $s.txt; done
