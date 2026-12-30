#!/bin/sh
# Gaia visits of the star, colour table of dwarf stars (Pecaut & Mamajek), and 4000 single stars with infrared data
set -e
curl -s "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+1926043930311357312" -o epoch.csv
curl -s https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt -o eem.txt
python3 tap.py ctl.csv "SELECT TOP 4000 g.source_id,g.parallax,g.phot_g_mean_mag,g.phot_bp_mean_mag,g.phot_rp_mean_mag,t.j_m,t.h_m,t.ks_m,w.w1mpro,w.w2mpro FROM gaiadr3.gaia_source AS g JOIN gaiadr3.tmass_psc_xsc_best_neighbour AS x USING (source_id) JOIN gaiadr1.tmass_original_valid AS t ON x.original_ext_source_id=t.designation JOIN gaiadr3.allwise_best_neighbour AS y ON g.source_id=y.source_id JOIN gaiadr1.allwise_original_valid AS w ON y.allwise_oid=w.allwise_oid WHERE g.parallax BETWEEN 5 AND 8 AND g.parallax_over_error>100 AND g.ruwe<1.1 AND g.bp_rp BETWEEN 1.2 AND 2.0 AND ABS(g.b)>30 AND t.ph_qual='AAA' AND g.random_index<250000000"
