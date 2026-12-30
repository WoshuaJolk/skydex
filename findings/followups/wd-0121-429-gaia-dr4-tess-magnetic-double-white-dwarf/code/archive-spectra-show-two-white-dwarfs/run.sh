#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python reduce.py > reduce.txt; python tell.py > tell.txt; python spin.py > spin.txt
python vlt.py > vlt.txt; python vltv.py > vltv.txt; python stack.py; python two.py > two.txt; python variants.py > variants.txt; python checks.py > checks.txt
