#!/bin/bash
# public data, no login needed; about 220 MB
mkdir -p lc anc; bash lst.sh; python3 mast.py > mast.txt
awk -F, 'NR>1{print $2}' sp.csv | xargs -P6 -I{} bash anc.sh {}
awk '$1=="QLP"||$1=="SPOC"&&$2!=96{print $5}' mast.txt | xargs -P6 -I{} sh -c 'curl -sL -o lc/$(basename {}) "https://mast.stsci.edu/api/v0.1/Download/file?uri={}"'
