#!/bin/sh
# ASAS-SN Sky Patrol V3: the star and five neighbours. e_gaia.csv is gaia.csv (giant-blue-outburst) of the entry.
B=https://asassn-v3.ifa.hawaii.edu/v3/stars
curl -s "$B/116276872/lc?format=csv" -o g1.csv
for i in 116276870 116276938 116276883 116276884 116276882; do curl -s "$B/$i/lc?format=csv" -o k$i.csv; done
