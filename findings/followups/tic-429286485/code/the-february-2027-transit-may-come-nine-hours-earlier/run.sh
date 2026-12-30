#!/bin/bash
# numpy, scipy, astropy, requests; about two minutes
export OPENBLAS_NUM_THREADS=1
python3 tt.py > tt.txt; python3 pat.py entry > pat_entry.txt; python3 pat.py ours > pat_ours.txt
python3 egress.py > egress.txt; python3 start.py > start.txt; python3 plan.py > plan.txt; python3 pts.py
