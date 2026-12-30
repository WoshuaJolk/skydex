#!/bin/bash
# one = 4523288483311597056, two = 4248854126236360448, three = 6557083934663290752
export OPENBLAS_NUM_THREADS=1
for s in mass lit test plant; do python $s.py > $s.txt; done
for n in one two three; do python sk.py $n; done > sk.txt
