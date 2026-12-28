# Gaia DR4 visit spectra (one csv per visit) and TESS cutouts
S=1561057441995578752; mkdir -p sp
curl -sL "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$S&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD" -o spec.zip && python3 -I -m zipfile -e spec.zip sp
sh fetch.sh; python3 sload.py; gcc -O3 -shared -fPIC nk.c -o nk.so -lm
