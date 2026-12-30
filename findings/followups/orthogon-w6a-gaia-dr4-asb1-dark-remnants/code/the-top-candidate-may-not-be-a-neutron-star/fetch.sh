#!/bin/bash
# Raw Gaia DR4 passes, speeds, spectra and catalogue rows of the three stars; table of normal stars (Pecaut & Mamajek)
mkdir -p ea; L="4523288483311597056 4248854126236360448 6557083934663290752"; I=${L// /,}
for i in $L; do curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($I)"
for t in nss_two_body_orbit ap_rvs ap_xp; do python tap.py $t.csv "SELECT * FROM gaiadr4.$t WHERE source_id IN ($I)"; done
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python rv.py $L; python getsp.py
