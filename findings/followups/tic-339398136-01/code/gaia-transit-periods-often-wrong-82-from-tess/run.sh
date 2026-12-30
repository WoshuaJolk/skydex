#!/bin/sh
# run after fetch.sh (searches: about 50 minutes on one core)
set -e
export OPENBLAS_NUM_THREADS=1
python3 match.py > match.txt
python3 when.py > when.txt
python3 bls.py tic.json z.json 0 1
python3 bls.py ticK.json zK.json 0 1
python3 epo3.py
python3 prior.py
python3 judge.py > judge.txt
python3 known.py > known.txt
python3 final.py > final.txt
