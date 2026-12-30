#!/bin/bash
# public data, no login needed; about 400 MB
mkdir -p sp e ref
B=https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/hip-64443-b
for f in coralie_rvs.csv gaia_transit_astrometry.csv; do curl -sf -o e/$f $B/$f; done
D=https://dataportal.eso.org/dataPortal/file
awk -F, 'NR>1{print $1}' e/coralie_rvs.csv | xargs -P6 -I{} sh -c 'curl -sfL -o "sp/$(echo {} | tr : _).fits" "'$D'/{}"'
python3 stars.py > stars.txt; python3 k2.py > k2.txt; python3 hk.py > harps.txt
while read s id; do mkdir -p ref/$s; curl -sfL -o "ref/$s/$(echo $id | tr : _).fits" "$D/$id"; done < ref.txt
