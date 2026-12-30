#!/bin/sh
# VLASS quick look images of the six fields (23 images, 1.2 GB)
set -e
for i in j1512-1843 j0238-1549 j0440-2314 j0142-3723 j2321-0342 j0550-1726; do curl -s "https://skydex.org/$i-radio-brightening.md" > $i-radio-brightening.md; done
mkdir -p im
python3 q.py
python3 dl.py
