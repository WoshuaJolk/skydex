#!/bin/bash
# public data, no login needed; about 1 GB
set -e
mkdir -p sp e
B=https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/hd-71251-83d
for f in spectra.csv nightly_speeds.csv gaia_positions.csv; do curl -sf -o e/$f $B/$f; done
python3 lst.py > lst.txt
awk -F, '$2=="CORALIE"{print $6}' lst.csv | tr -d '\r"' | xargs -P6 -I{} sh -c 'curl -sfL -o "sp/$(echo {} | tr : _).fits" "https://dataportal.eso.org/dataPortal/file/{}"'
curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJS/254/42&HIP=41351&-out.all" | grep -v '^#' > hgca.txt
