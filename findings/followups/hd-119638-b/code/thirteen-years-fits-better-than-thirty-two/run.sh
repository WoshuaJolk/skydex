#!/bin/bash
# numpy, scipy, astropy, requests; about ten minutes on nine cores
export OPENBLAS_NUM_THREADS=1
python3 rvs.py > rvs.txt; python3 jerk.py > jerk.txt
for s in own entry; do python3 prof.py $s > /dev/null; python3 seed.py $s > seed_$s.txt; python3 jit.py $s > jit_$s.txt; python3 node.py $s > node_$s.txt; done
for m in full clean harps own; do python3 like.py $m > like_$m.txt; done
(python3 null.py clean 100 60; python3 null.py clean 32 60; python3 null.py full 32 60) > null.txt
python3 fc.py > fc.txt; python3 pts.py
