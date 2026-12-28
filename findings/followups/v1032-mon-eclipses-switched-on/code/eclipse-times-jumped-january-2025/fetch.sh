#!/bin/sh
# Public data. Run from this folder (needs python3, gcc and the Skydex repository around it).
cp -r ../../../../code/v1032-mon-eclipses-switched-on tj          # the entry's own eclipse model and tables
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/47796802/lc?format=csv" > as.csv
for s in 6 33 87 110 111; do mkdir -p tc/s$s
 curl -s "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=101.433141&dec=-8.843198&y=11&x=11&units=px&sector=$s" > tc/$s.zip
 python3 -I -c "import zipfile;zipfile.ZipFile('tc/$s.zip').extractall('tc/s$s')"; done
gcc -O3 -shared -fPIC -o nk.so nk.c -lm
