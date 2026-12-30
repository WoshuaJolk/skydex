#!/bin/bash
# Raw Gaia DR4 passes, speeds, spectra and catalogue rows of both stars
mkdir -p ea sp_f sp_g; L="152503091702757632 3427396997566485504"; I=${L// /,}
for i in $L; do curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($I)"
python tap.py orb.csv "SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ($I)"
python rv.py $L; python getsp.py
