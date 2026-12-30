#!/bin/bash
# f = Gaia DR4 152503091702757632, g = Gaia DR4 3427396997566485504
export OPENBLAS_NUM_THREADS=1
for s in sky search scan sptest draws gaiaonly three plant124 spec124; do [ -f $s.py ] && python $s.py > $s.txt; done
