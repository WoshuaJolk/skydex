#!/bin/sh
set -e
export OPENBLAS_NUM_THREADS=1
python3 rv.py > rv.txt
python3 geo.py > geo.txt
for s in J0037 J2150 J0925; do python3 sky.py $s > sky_$s.txt; done
for s in ecl scan asas shape joint others pair; do python3 $s.py > $s.txt; done
