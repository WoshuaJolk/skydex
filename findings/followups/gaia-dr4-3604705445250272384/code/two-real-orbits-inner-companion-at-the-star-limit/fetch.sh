#!/bin/bash
# Raw Gaia DR4 passes, speeds and spectra of LP 797-73; spectra of three bright dwarfs of the same colour; nearby dwarfs; table of normal stars. J, H and K of 2MASS: 12.333, 11.770, 11.478
mkdir -p ea; i=3604705445250272384
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"
python tap.py nearby.csv "SELECT source_id,phot_g_mean_mag,bp_rp,parallax,ruwe FROM gaiadr4.gaia_source WHERE parallax>40 AND phot_g_mean_mag<16 AND bp_rp BETWEEN 2.7 AND 3.35"
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
python rv.py $i 3187115498866675456 6663600360560306560 2879455480942629248; python getsp.py lp m1 m2 m3
