#!/bin/bash
# Raw Gaia DR4 passes and speeds of the star; its LAMOST plate of February 2012; LAMOST spectra of like giants and F dwarfs; table of normal stars
mkdir -p ea lam; i=3131768140812632192; v="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/156"; o="-out=ObsID,Teff,logg,%5BFe/H%5D,snrg,snru,RV,GaiaDR2"
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"; python rv.py $i
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
curl -s "$v/dr7lrs&ObsID=44501001..44516250&-out.max=6000&-out=ObsID,LMJD,RAJ2000,DEJ2000,snrg,snri,z,e_z,Class,GaiaDR2" > plate.tsv
curl -s "$v/dr7slrs&Teff=4720..4820&logg=2.4..2.75&%5BFe/H%5D=-0.33..-0.09&snrg=40..90&-out.max=3000&$o" > like.tsv
curl -s "$v/dr7slrs&Teff=6250..6400&logg=4.0..4.35&%5BFe/H%5D=-0.33..-0.05&snrg=%3E150&-out.max=300&$o" > fstars.tsv
curl -s "$v/dr7slrs&ObsID=44501001..44516250&-out.max=5000&$o" | awk -F'\t' '$1+0>4e7 && $2>=4620 && $2<=4920 && $3>=2.15 && $3<=3 && $4>=-.45 && $4<=.1 && $5>12' > platel.tsv
python plate.py > plate.txt; python getlam.py; python getg.py
