#!/bin/sh
# Public data for the three candidates (order: TIC 60649942, 435235950, 91638966)
I="1768638601593132032 2813440493572665088 4953642797616088192"
mkdir -p ep; python3 ep.py $I        # Gaia DR4 visits
python3 rv.py $I                     # Gaia DR4 velocities -> rv_*.csv
python3 tget.py                      # TESS cutouts of TIC 91638966 -> t9/
sed "s/'t9'/'t4'/;s/t9\//t4\//g;s/RA,DE=.*/RA,DE=351.8914084,14.5690371/;s/^S=.*/S=[56,83]/" tget.py > tget4.py; python3 tget4.py   # TIC 435235950 -> t4/
# ASAS-SN light curves
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/41627775/lc?format=csv" > as4.csv; sleep 5
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/18638047/lc?format=csv" > as6.csv
