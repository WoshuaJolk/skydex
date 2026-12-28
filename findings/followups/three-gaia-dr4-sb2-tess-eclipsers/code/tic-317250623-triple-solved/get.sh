# folders a, b, c: Gaia velocities (attached). Raw spectra for star a and TESS cutouts are downloaded here
S=5193353340543454848; mkdir -p a/sp
curl -sL "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$S&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD" -o a/spec.zip && python3 -I -m zipfile -e a/spec.zip a/sp
bash fetch.sh; (cd a && python3 ../sload.py); gcc -O3 -shared -fPIC nk.c -o nk.so -lm
