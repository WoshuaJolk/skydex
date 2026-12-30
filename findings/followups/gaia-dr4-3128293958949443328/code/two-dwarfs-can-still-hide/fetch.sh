#!/bin/bash
# Raw Gaia DR4 passes, speeds and catalogue rows of both stars; orbits of binaries for the parallax correction; LAMOST plates; table of normal stars
mkdir -p ea; L="3128293958949443328 2768541352135906688"; I=${L// /,}
for i in $L; do curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"; done
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN ($I)"
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
v(){ curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/156/dr7lrs&ObsID=$1&-out.max=6000&-out=ObsID,LMJD,RAJ2000,DEJ2000,snrg,snri,z,e_z,Class,GaiaDR2" > $2; }
v 30101001..30116250 plate.tsv; v 619601001..619616250 plate2.tsv
python rv.py $L; python pop.py
