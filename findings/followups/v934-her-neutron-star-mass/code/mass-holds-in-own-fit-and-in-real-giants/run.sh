#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python v934.py > v934.txt; python ctl.py > ctl.txt; python hip.py > hip.txt; python halves.py > halves.txt
