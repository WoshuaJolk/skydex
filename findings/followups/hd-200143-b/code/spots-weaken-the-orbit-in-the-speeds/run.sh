#!/bin/bash
# numpy, scipy, astropy, pandas, requests; about five minutes on eight cores
export OPENBLAS_NUM_THREADS=1
(cd zen/HD200143 && python3 code/orbit_fit.py check) > entry_check.txt
python3 rvs.py > rvs.txt; python3 act.py > act.txt; python3 gaia.py > gaia.txt; python3 spin.py > spin.txt
python3 gp.py 4000 > gp.txt; python3 sim.py > sim.txt; python3 check16.py > check16.txt
