#!/bin/sh
# speeds, spectra and Gaia epochs of HD 66653 (HIP 39330)
set -e
curl -s -H "Accept: application/json" "https://spectroscopy-webapp-pg.obsuksprd2.unige.ch/target/HD66653/timeseries/radial-velocities" -o d.json
curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2bA/709/A213&Target=HIP39330&-out.max=1000" > viz.tsv
curl -s "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+5518807064384744832" -o epoch.csv
curl -s -G https://archive.eso.org/tap_obs/sync --data-urlencode REQUEST=doQuery --data-urlencode LANG=ADQL --data-urlencode FORMAT=csv --data-urlencode "QUERY=SELECT dp_id,instrument_name,t_min,obs_release_date,snr,dataproduct_type FROM ivoa.ObsCore WHERE INTERSECTS(s_region,CIRCLE('',120.61158,-46.33519,0.01))=1 AND instrument_name IN ('CORALIE','HARPS','FEROS') ORDER BY t_min" > obs.csv
mkdir -p sp
awk -F, '$2=="CORALIE"||$2=="HARPS"{print $1}' obs.csv | xargs -P 6 -I{} curl -s -o sp/{}.fits https://dataportal.eso.org/dataPortal/file/{}
