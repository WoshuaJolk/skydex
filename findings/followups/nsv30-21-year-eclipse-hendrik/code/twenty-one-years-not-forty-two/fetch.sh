#!/bin/sh
# ASAS-SN Sky Patrol V3, NSVS red variable catalogue (mirror). e_gaia.csv and e_ztf_g.csv are gaia.csv and ztf_g.csv of the entry.
# Plates: python3 dfetch.py, then praw.py. Calibration stars: python3 pick.py, then xargs -P 6 -L 1 sh cal.sh < cal.txt
mkdir -p cal
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/9732224/lc?format=csv" -o v3.csv
curl -sL "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/AJ/128/2965&-out=NSVS,RAJ2000,DEJ2000,Rmag,Per,Amp,Ksmag,2MASS&-out.max=20000" > nsvs_all.tsv
