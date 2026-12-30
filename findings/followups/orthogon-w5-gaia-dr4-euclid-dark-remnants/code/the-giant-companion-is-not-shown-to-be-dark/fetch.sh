#!/bin/bash
# Raw Gaia DR4 passes, speeds and catalogue rows of the two stars; orbits of 46,000 binaries; table of normal stars (Pecaut & Mamajek)
mkdir -p ea; L="2917354822118727680 4895923419320946944"; I=${L// /,}
for i in $L; do curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($I)"
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python rv.py $L; python pop.py
