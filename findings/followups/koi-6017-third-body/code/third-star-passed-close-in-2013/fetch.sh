# Gaia DR4 epoch astrometry and TESS cutouts of KOI-6017
curl -s -m 90 -o EPOCH_ASTROMETRY.dat "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+2053604669465240704&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"
mkdir -p tc; for s in 14 40 41 54 55 74 75 81 82; do curl -sL -m 120 -o tc/$s.zip "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=292.174471&dec=41.29064&y=9&x=9&sector=$s"; done
