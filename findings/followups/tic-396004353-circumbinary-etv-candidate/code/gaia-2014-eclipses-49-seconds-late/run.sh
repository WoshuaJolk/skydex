#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python etv.py > etv_out.txt; python clock.py > clock.txt; python asas.py > asas.txt; python old3.py > old3.txt
python model.py > model.txt; python robust.py > robust.txt; python predict.py > predict.txt
