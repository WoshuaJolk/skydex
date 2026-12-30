#!/bin/bash
# numpy, scipy, astropy, requests; about five minutes on nine cores
export OPENBLAS_NUM_THREADS=1
python3 act.py > act.txt; python3 rvs.py > rvs.txt; python3 col.py > col.txt; python3 corr.py > corr.txt; python3 cyc.py > cyc.txt
python3 outer.py ours > outer.txt; python3 outer.py header > outer_header.txt; python3 plant.py ours > plant.txt; python3 pts.py
