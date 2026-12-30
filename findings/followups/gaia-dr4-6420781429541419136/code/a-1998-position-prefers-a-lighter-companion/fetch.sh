#!/bin/bash
# Raw Gaia DR4 passes and speeds of the star, Gaia stars around it, the old motions of UCAC5 and SPM4 (VizieR), table of normal stars
mkdir -p ea; i=6420781429541419136
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"; python rv.py $i
python tap.py field.csv "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe,parallax FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(291.62481,-69.42687,1.17)) AND phot_g_mean_mag BETWEEN 11.4 AND 13.8"
V="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-c=291.62481-69.42687&-c.rm=70&-out.max=20000"
curl -s "$V&-source=I/340/ucac5&-out=RAJ2000,DEJ2000,EPucac,pmRA,e_pmRA,pmDE,e_pmDE,Gmag,Nu&Gmag=11.5..13.7" | grep -v '^#' > ucac.tsv
curl -s "$V&-source=I/320/spm4&-out=RAJ2000,DEJ2000,pmRA,e_pmRA,pmDE,e_pmDE,Ep1,Ep2,N1,Vmag&Vmag=11.7..13.9" | grep -v '^#' > spm.tsv
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
