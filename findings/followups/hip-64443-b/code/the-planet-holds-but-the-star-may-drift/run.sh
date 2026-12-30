#!/bin/bash
# numpy, scipy, astropy, requests; about four minutes on eight cores
export OPENBLAS_NUM_THREADS=1
python3 rvs.py > rvs.txt; python3 fit.py > fit.txt; python3 k2an.py > k2an.txt; python3 cut.py > cut.txt; python3 jump.py std_all.csv > jump.txt
python3 jumpall.py std_all.csv > jumpall.txt; python3 ctl.py > ctl.txt
for s in HD110255 HD154540 HD218566; do python3 refrv.py $s; done > refrv.txt
python3 drift.py > drift.txt; python3 null.py > null.txt; python3 last.py > last.txt; python3 fore.py > fore.txt; python3 pts.py
