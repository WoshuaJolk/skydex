# Gaia raw spectra of both stars (velocities are attached in folders d and e), TESS cutouts
for q in "d 4639313691912821120" "e 1607142166203524224"; do set -- $q; mkdir -p $1/sp
curl -sL "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$2&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD" -o $1/spec.zip; python3 -I -m zipfile -e $1/spec.zip $1/sp; (cd $1; python3 ../sload.py); done
bash fetch.sh
