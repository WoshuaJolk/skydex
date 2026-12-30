#!/bin/bash
# Raw Gaia DR4 passes, speeds and spectra of L 64-33 and of 40 normal red dwarfs of the same colour and brightness (list in getsp.py); table of normal stars
mkdir -p ea; ids=$(grep -oE "'[0-9]{15,}'" getsp.py | tr -d "'")
for i in $(echo $ids | cut -d' ' -f1-25); do curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=5242285490629566592"
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python rv.py $ids; python getsp.py
