#!/bin/bash
# public data, no login needed
set -e
mkdir -p sp ev
B=https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/g-62-34-b
curl -sf -o ev/verify.txt $B/verify.py; curl -sf -o entry_summary.json $B/summary.json
curl -sf -o entry_rv.csv $B/radial_velocities.csv; curl -sf -o entry_gaia.csv $B/gaia_transit_astrometry.csv
python3 lst.py > lst.txt
awk -F, '$2=="HARPS"{print $6}' lst.csv | tr -d '\r"' | while read i; do curl -sfL -o "sp/$(echo $i | tr : _).fits" "https://dataportal.eso.org/dataPortal/file/$i"; done
Z="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-c=200.394335+3.765132&-c.rd=1.2"
curl -sf -o uc.tsv "$Z&-source=I/340/ucac5&-out.max=5000&-out.all&f.mag=<12.6"
curl -sf -o dr3.tsv "$Z&-source=I/355/gaiadr3&-out.max=20000&-out=Source,RA_ICRS,DE_ICRS,Plx,pmRA,pmDE,RUWE,Gmag,NSS&Gmag=<12.8"
