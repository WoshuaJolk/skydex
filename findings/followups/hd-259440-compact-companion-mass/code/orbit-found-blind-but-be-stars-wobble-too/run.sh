#!/bin/bash
export OPENBLAS_NUM_THREADS=1
python hd.py > hd.txt; python period.py > period.txt; python post.py > post.txt
python pop.py ctl.csv; python pop.py ctl.csv noise; python pop.py be.csv; python see.py > pop.txt
python -c "
from hd import *
g=scan((I,0.,False));csv.writer(open('pts_scan.csv','w')).writerows([('period','gain')]+[(round(p,1),round(x,2)) for p,x in zip(PG,g)])"
