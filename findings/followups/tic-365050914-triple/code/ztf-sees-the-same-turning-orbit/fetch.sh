#!/bin/sh
# Public data. Run from this folder.
mkdir -p ep tj
Z=https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves
curl -s "$Z?POS=CIRCLE%20305.6466936%2059.7103515%200.0007&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" > ztf.csv
curl -s "$Z?POS=CIRCLE%20305.64551%2059.71556%200.0004&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" > nbr.csv   # neighbour
python3 ep.py 2188705511456309120        # Gaia DR4 visits
U=https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/tic-365050914-triple
for f in tic365050914_inclination.csv tic365050914_model.json; do curl -s $U/$f > tj/$f; done
