#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python run2.py > run2.txt
python masses.py > masses.txt
python plant.py > plant.txt
python grid.py > grid.txt
python colour.py > colour.txt
python swinglp.py > swinglp.txt
