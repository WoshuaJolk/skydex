#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 color.py > color.txt
python3 pix.py > pix.txt
for a in a b; do python3 shape.py $a; done > shape.txt
python3 rest.py > rest.txt
python3 spk.py > spk.txt
python3 swing.py > swing.txt
python3 limits.py > limits.txt
python3 prof.py
