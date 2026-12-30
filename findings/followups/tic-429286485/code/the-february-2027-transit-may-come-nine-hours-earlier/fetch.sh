#!/bin/bash
# public data, no login needed; about 150 MB
set -e
mkdir -p tc lc nb
for s in 9 36 63 90 100; do curl -sfL -o tc/s$s.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=167.641071&dec=-23.202463&y=13&x=13&units=px&sector=$s"; python3 -c "import zipfile;zipfile.ZipFile('tc/s$s.zip').extractall('tc/')"; done
python3 mast.py | sort > mast.txt
grep -v "ELEANOR\|T16\|TGLC" mast.txt | awk '{print $1"_"$2"_"$3" "$5}' | xargs -P8 -n2 sh -c 'curl -sfL -o lc/$0.fits "https://mast.stsci.edu/api/v0.1/Download/file?uri=$1"'
python3 nbl.py
xargs -a nb.txt -P8 -I{} sh -c 'curl -sfL -o nb/$(basename {}) "https://mast.stsci.edu/api/v0.1/Download/file?uri={}"'
