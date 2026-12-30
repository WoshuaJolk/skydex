#!/bin/sh
# run after fetch.sh (about 15 minutes on one core)
set -e
export OPENBLAS_NUM_THREADS=1
python3 fop.py > fop.txt
python3 conf.py > conf.txt
python3 all.py > all.txt
python3 alias.py > alias.txt
python3 alias2.py > alias2.txt
python3 plant.py > plant.txt
python3 dl3.py
python3 second.py > second.txt
python3 drift.py > drift.txt
python3 durs.py > durs.txt
python3 dur2.py > dur2.txt
python3 boot.py > boot.txt
