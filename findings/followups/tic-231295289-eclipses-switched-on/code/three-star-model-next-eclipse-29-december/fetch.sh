#!/bin/sh
# Public data. Run from this folder.
I=4748986643889357824
mkdir -p ep tj
python3 ep.py $I; python3 rv.py $I        # Gaia DR4 visits and velocities
U=https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/tic-231295289-eclipses-switched-on/data
curl -s $U/eclipses.csv > tj/eclipses.csv # eclipse times and depths measured by the entry
curl -sL https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt > eem.txt
A=https://asassn-v3.ifa.hawaii.edu/v3/stars
n=1; for s in 93798563 93798580 93798478 93798581; do curl -s "$A/$s/lc?format=csv" > n$n.csv; n=$((n+1)); sleep 3; done
cp n1.csv as.csv
