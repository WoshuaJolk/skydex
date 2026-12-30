#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 pop.py > pop.txt
python3 kinds.py | tail -3 | head -2 > kinds.txt
python3 ecc.py > ecc.txt
python3 bright.py > bright.txt
python3 dur.py > dur.txt
