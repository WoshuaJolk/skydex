#!/bin/sh
# catalogs of the six batches, ExoFOP lists, Gaia DR4 rows, and about 1200 TESS light curves (0.5 GB)
set -e
for i in 001 002-part-1 002-part-2 002-part-3 002-part-4 002-part-5; do curl -sf "https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/validated-planets-batch-$i/catalog.csv" -o c_$i.csv; done
curl -s "https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv" -o toi.csv
curl -s "https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv" -o ctoi.csv
python3 gq.py
mkdir -p lc sp
python3 lst2.py
python3 dl2.py
