#!/bin/bash
# Raw Gaia DR4 passes, speeds and spectra of the star; table of normal stars
mkdir -p ea; i=1106573382943852032
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python rv.py $i; python getsp.py s
