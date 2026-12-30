#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python astclock.py > astclock.txt; python phot.py > phot.txt
for k in mean catalogue images; do python joint.py $k > joint_$k.txt; python parts.py $k > parts_$k.txt; done
python offset.py > offset.txt; python compare.py > compare.txt; python plot.py > plot.txt
