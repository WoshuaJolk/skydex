#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python run1.py > run1.txt
python third.py > third.txt
python pts.py
python joint.py > joint.txt
