#!/bin/bash
# public data, no login needed
set -e
mkdir -p sp ev
B=https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/hd-119638-b
curl -sf -o ev/verify.txt $B/verify.py
curl -sf -o entry_summary.json $B/summary.json
curl -sf -o entry_radial_velocities.csv $B/radial_velocities.csv
curl -sf -o entry_gaia_transit_astrometry.csv $B/gaia_transit_astrometry.csv
curl -sf -o ea.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+3606091998132474752"
python3 lst119.py > lst.txt
awk -F, '$2=="HARPS"{print $6}' lst.csv | tr -d '\r"' | while read i; do curl -sfL -o "sp/$(echo $i | tr : _).fits" "https://dataportal.eso.org/dataPortal/file/$i"; done
