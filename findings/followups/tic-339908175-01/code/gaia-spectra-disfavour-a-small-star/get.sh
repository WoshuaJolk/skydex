# epoch spectra of Gaia DR4 sources -> sp/<id>/*.csv   usage: get.sh id...
for i in "$@"; do (
 for k in $(seq 12); do [ $(stat -c %s sp_$i.zip 2>/dev/null || echo 0) -gt 20000 ] && break; curl -s -m 60 -o sp_$i.zip "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$i&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"; sleep 1; done
 mkdir -p sp/$i; python3 -I -m zipfile -e sp_$i.zip sp/$i; echo $i $(ls sp/$i | wc -l) ) & done; wait
