#!/bin/sh
# Public data. Run from this folder.
I=3652999431915754112; mkdir -p sp ep tc/s51
curl -s -o spec.csv.zip "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$I&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"
python3 -I -c "import zipfile;zipfile.ZipFile('spec.csv.zip').extractall('sp')"
python3 rv.py $I; python3 dbl.py; python3 ep.py $I; python3 sload.py      # Gaia velocities (single and double) and brightness
curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=218.157125&dec=-0.793115&y=11&x=11&units=px&sector=51" -o tc/51.zip
python3 -I -c "import zipfile;zipfile.ZipFile('tc/51.zip').extractall('tc/s51')"
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/57623070/lc?format=csv" > as.csv
