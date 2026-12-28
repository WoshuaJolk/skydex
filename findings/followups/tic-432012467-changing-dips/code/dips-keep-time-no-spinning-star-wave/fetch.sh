#!/bin/sh
# Public data. Run from this folder.
R=129.36487; D=4.976457
for s in 7 34 61 88; do mkdir -p tc/s$s
 curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$R&dec=$D&y=13&x=13&units=px&sector=$s" -o tc/$s.zip
 python3 -I -c "import zipfile;zipfile.ZipFile('tc/$s.zip').extractall('tc/s$s')"; done
curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20$R%20$D%200.0007&FORMAT=CSV&BAD_CATFLAGS_MASK=32768" > ztf.csv
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/10616931/lc?format=csv" > as.csv
mkdir -p ep; python3 ep.py 594482164495322496; python3 rv.py 594482164495322496      # Gaia DR4 visits
