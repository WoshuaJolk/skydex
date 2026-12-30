#!/bin/bash
# Raw Gaia DR4 passes of the five stars; their spectra and those of two template stars; Gaia table; table of normal stars; SDSS speeds of similar stars and their Gaia speeds
mkdir -p ea mm; five="1523197786317099008 3200647944384063616 5110226962947876096 3557553645007308800 5136025521527939072"
for i in $five; do curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($(echo $five | tr ' ' ','))"
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python rv.py $five 5871764831114179968 748099813094288896
python getsp.py
python sdsslist.py; seq 0 300 3300 | xargs -P 6 -I{} python match.py {} 300 a mm/{}.csv
