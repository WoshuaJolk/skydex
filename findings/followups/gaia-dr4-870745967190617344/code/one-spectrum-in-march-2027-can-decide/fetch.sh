#!/bin/bash
# Raw Gaia DR4 passes and speeds of the star; the LAMOST plate of 18 December 2012 and 61 of its spectra; table of normal stars
mkdir -p ea; i=870745967190617344
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/156/dr7lrs&ObsID=92101001..92116250&-out.max=6000&-out=ObsID,LMJD,RAJ2000,DEJ2000,snrg,snri,z,e_z,Class,GaiaDR2" > plate.tsv
python rv.py $i; python plate.py > plate.txt; python getlam.py
