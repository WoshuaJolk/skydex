#!/bin/bash
# HD 259440: raw Gaia DR4 passes; 200 single stars and 80 other Be stars of the same brightness
mkdir -p ea; i=3131822364779745536
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"
python tap.py like.csv "SELECT TOP 1500 source_id,l,b,phot_g_mean_mag,bp_rp,parallax,parallax_error,ruwe,astrometric_excess_noise,astrometric_matched_transits,random_index FROM gaiadr4.gaia_source WHERE phot_g_mean_mag BETWEEN 8.5 AND 9.3 AND bp_rp BETWEEN 0.4 AND 1.5 AND parallax BETWEEN 0.2 AND 3 AND ruwe<1.4 AND astrometric_matched_transits BETWEEN 75 AND 130 AND ABS(b)<25"
python getctl.py 200; python getbe.py
