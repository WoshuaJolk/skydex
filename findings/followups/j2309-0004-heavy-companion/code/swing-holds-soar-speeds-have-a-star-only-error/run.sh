#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python reduce.py > reduce.txt; python zero.py > zero.txt; python soarv.py > soarv.txt
python orbit2.py > orbit2.txt; python joint2.py > joint2.txt; python nights.py > nights.txt; python slit.py > slit.txt; python moon.py > moon.txt
python light.py > light.txt; python ground.py > ground.txt; python ctl.py > ctl.txt; python beam.py > beam.txt; python speed.py > speed.txt
