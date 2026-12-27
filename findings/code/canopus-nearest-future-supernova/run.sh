#!/bin/sh
# Everything, from the public archives. Needs numpy, pandas, scipy and matplotlib. Takes about 15 minutes.
# Copy this folder first: the run replaces stars.csv with a longer list that also keeps the stars that cannot explode.
set -e
cd "$(dirname "$0")"
sh fetch.sh
python3 1_star_list.py
python3 2_first_run.py
python3 simulate.py
python3 3_stress_tests.py
python3 4_quiet_spot.py
python3 figure.py
