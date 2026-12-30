#!/bin/bash
# Raw Gaia DR4 passes and speeds of the star, Gaia stars around it, old motions of UCAC5 (VizieR), table of normal stars
mkdir -p ea; i=6112394840593855616
curl -s -o ea/$i.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$i"
python tap.py g4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id=$i"; python rv.py $i
python tap.py field.csv "SELECT source_id,ra,dec,pmra,pmdec,pmra_error,phot_g_mean_mag,bp_rp,ruwe FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',206.608588,-41.310899,1.3)) AND phot_g_mean_mag BETWEEN 10.3 AND 12.8"
curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/340/ucac5&-c=206.608588-41.310899&-c.rd=1.2&-out.max=50000&f.mag=10.3..13&-out=RAJ2000,DEJ2000,pmRA,pmDE,e_pmRA,e_pmDE,EPucac" | grep -v '^#' > ucac.tsv
curl -sL -o mam.txt https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt
