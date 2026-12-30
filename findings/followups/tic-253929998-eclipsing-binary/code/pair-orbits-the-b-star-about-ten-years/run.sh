#!/bin/bash
# numpy, scipy, astropy, requests; about ten minutes on nine cores
export OPENBLAS_NUM_THREADS=1
python3 gparam.py > gparam.txt; python3 bright.py > bright.txt
python3 etv.py > etv.txt
python3 spd.py > spd.txt; python3 spd2.py > spd2.txt
python3 runs.py main > main.txt; python3 runs.py perm 119 > perm.txt
python3 scan2.py > scan2.txt; python3 scan3.py GH > scan3_GH.txt; python3 scan3.py GE > scan3_GE.txt; python3 scan4.py GEH > scan4.txt
python3 mc.py 1200 > mc.txt; python3 pred.py > pred.txt
