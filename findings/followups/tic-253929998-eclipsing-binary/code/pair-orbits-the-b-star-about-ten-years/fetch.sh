#!/bin/bash
# public data, no login needed
set -e
mkdir -p tc xs
G="https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+"
curl -sf -o ea.csv "${G}6601089375009046528"
for s in 1 28 68 95 96 106; do curl -sLf -o tc/$s.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=338.521791&dec=-32.142176&y=13&x=13&units=px&sector=$s"; done
python3 eso_list.py 338.521791 -32.142176 > xs.txt
grep XSHOOTER xs.txt | awk -F, '$5<0.0000006{print $9}' | while read i; do curl -sLf -o "xs/$(echo $i | tr : _).fits" "https://dataportal.eso.org/dataPortal/file/$i"; done
python3 near.py > near.txt
bash getbr.sh
