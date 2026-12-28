#!/bin/sh
# about 3 minutes on 10 cores; scan.py made the two scan_*.txt files (scan.py 1 1 0 and scan.py 0 1 1000)
set -e
export OPENBLAS_NUM_THREADS=1
python3 -W ignore runs.py > runs.txt; python3 -W ignore old.py > old.txt; python3 -W ignore plates.py > plate_times.txt
