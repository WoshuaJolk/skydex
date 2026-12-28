# Gaia DR4 epoch astrometry of V2363 Cyg; ep.py and rv.py read brightness and speeds per pass from the public bulk files
mkdir -p ep; curl -s -m 90 -o EPOCH_ASTROMETRY.dat "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+2133175393951494272&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"
python3 ep.py 2133175393951494272
