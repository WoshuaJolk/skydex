#!/bin/bash
# numpy, scipy, astropy, requests; about six minutes on eight cores
export OPENBLAS_NUM_THREADS=1
python3 tess.py > tess.txt; python3 fe.py > fe.txt; python3 cal.py > cal.txt; python3 use.py > use.txt; python3 cor.py > cor.txt
python3 lim.py > lim.txt; python3 gp.py > gp.txt; python3 pts.py > pts.txt
