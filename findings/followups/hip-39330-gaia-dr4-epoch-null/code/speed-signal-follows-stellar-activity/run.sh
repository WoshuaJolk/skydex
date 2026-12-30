#!/bin/sh
# run after fetch.sh; early.csv holds the check of the CORALIE level from other stars
set -e
export OPENBLAS_NUM_THREADS=1
python3 ca.py > ca.txt
python3 data.py
for s in drift hk within fit pred gaia last pts; do python3 $s.py > $s.txt; done
for s in HARPS paper archive; do python3 latent.py 4 $s; done > latent.txt
python3 ctl.py 4 40 > ctl.txt
