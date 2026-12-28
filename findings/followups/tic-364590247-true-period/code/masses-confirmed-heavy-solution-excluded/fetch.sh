#!/bin/sh
# Public data. Run from this folder inside the Skydex repository.
I=4648510797446325888; C="ra=86.084751&dec=-75.268621"
cp ../../../../code/tic-364590247-true-period/light_curve.csv their_light_curve.csv
curl -s -o spec.csv.zip "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$I&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"
mkdir -p sp; python3 -I -c "import zipfile;zipfile.ZipFile('spec.csv.zip').extractall('sp')"
python3 rv.py $I; python3 sload.py
for s in 11 31 62 67 88 93 97; do mkdir -p tc/s$s
 curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?$C&y=11&x=11&units=px&sector=$s" -o tc/$s.zip
 python3 -I -c "import zipfile;zipfile.ZipFile('tc/$s.zip').extractall('tc/s$s')"; done
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/92026529/lc?format=csv" > as.csv
