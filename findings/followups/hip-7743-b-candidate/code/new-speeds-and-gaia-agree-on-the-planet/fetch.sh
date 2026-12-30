#!/bin/bash
# public data, no login needed
set -e
mkdir -p sp
python3 lst.py > lst.txt
awk -F, 'NR>1{print $6,$8}' lst.csv | tr -d '\r"' | awk '$2<"2026-12-29"{print $1}' | while read i; do curl -sfL -o "sp/$(echo $i | tr : _).fits" "https://dataportal.eso.org/dataPortal/file/$i"; done
curl -sf -o ea.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+4954335455582406528"
