#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python halo.py > halo.txt
python final.py stars > final_stars.txt
python final.py noise > final_noise.txt
python cmp.py > cmp.txt
python next.py > next.txt
python smooth.py > smooth.txt
