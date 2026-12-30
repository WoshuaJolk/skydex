#!/bin/sh
# LP 768-113: Gaia epochs, CARMENES DR1 speeds of all stars, list of known planets
set -e
curl -sf https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/lp-768-113-b/carmenes_rvs.csv -o carm.csv
curl -s "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+2450599697900838912" -o epoch.csv
python3 get.py
curl -s -G "https://exoplanetarchive.ipac.caltech.edu/TAP/sync" --data-urlencode "format=csv" --data-urlencode "query=select pl_name,hostname,ra,dec,pl_orbper,pl_rvamp,pl_bmassj from pscomppars where sy_dist<60" > nea.csv
