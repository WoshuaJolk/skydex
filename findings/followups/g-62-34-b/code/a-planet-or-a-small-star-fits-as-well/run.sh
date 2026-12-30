#!/bin/bash
# numpy, scipy, astropy, requests; about ten minutes on ten cores
export OPENBLAS_NUM_THREADS=1
python3 rvs.py > rvs.txt; python3 cmp.py > cmp.txt; python3 ucac.py > ucac.txt
for a in "all cf n" "drop cf n" "own cf n" "drop cf u" "own cf u" "drop raw u" "none cf u" "all cf u"; do python3 g62.py $a 10 > g62_${a// /_}.txt; done
for a in "all cf n" "drop cf n" "drop cf u" "own cf n" "own cf u"; do python3 mass.py $a 10 > mass_${a// /_}.txt; done
python3 fin.py > fin.txt; python3 pts.py
