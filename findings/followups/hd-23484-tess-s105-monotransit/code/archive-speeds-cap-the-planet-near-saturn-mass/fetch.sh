#!/bin/bash
# public data, no login needed; about 10 GB pass through, 700 MB are kept
mkdir -p sp lamp anc lc tc
python3 lst.py > lst.txt; python3 mast.py > mast.txt
awk -F, 'NR>1{print $6}' lst.csv | tr -d '\r"' | grep ADP | xargs -P6 -I{} sh -c 'curl -sfL -o "sp/$(echo {} | tr : _).fits" "https://dataportal.eso.org/dataPortal/file/{}"'
awk -F, '$2=="FEROS"{print $6}' lst.csv | tr -d '\r"' | xargs -P6 -I{} bash lamp.sh {}
grep "SPOC .* 120 " mast.txt | awk '{print $5}' | xargs -P5 -I{} sh -c 'curl -sL -o lc/$(basename {}) "https://mast.stsci.edu/api/v0.1/Download/file?uri={}"'
curl -sL -o tc/s105.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=56.038221&dec=-38.281770&y=21&x=21&units=px&sector=105"; python3 -m zipfile -e tc/s105.zip tc
