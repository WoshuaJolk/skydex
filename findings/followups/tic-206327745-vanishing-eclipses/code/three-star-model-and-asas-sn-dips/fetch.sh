#!/bin/sh
# Public data. Run from this folder.
I=6523430323281262208
mkdir -p ep
python3 ep.py $I; python3 rv.py $I        # Gaia DR4 visits and velocities
sh nss.sh                                 # Gaia DR4 wide orbit
curl -sL https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt > eem.txt
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/154985028/lc?format=csv" > as.csv
sh near.sh                                # neighbour stars
