# ZTF and Gaia measurements of the entry; neighbour stars from Gaia, 2MASS and WISE
cp ../../../../code/gaia-dr4-2074708077180885504-eclipsing-865d/*.csv .
B="https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?spatial=cone&radius=2400&radunits=arcsec&objstr=302.695073+41.813047&outfmt=1"
curl -s -G "$B&catalog=fp_psc&selcols=ra,dec,j_m,h_m,k_m,j_msigcom,h_msigcom,k_msigcom,ph_qual,cc_flg,jdate" --data-urlencode "constraints=k_m<13" -o tm.tbl
curl -s -G "$B&catalog=allwise_p3as_psd&selcols=ra,dec,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags,ext_flg" --data-urlencode "constraints=w1mpro<12.5" -o wi.tbl
curl -s https://gea.esac.esa.int/tap-server/tap/sync --data "REQUEST=doQuery&LANG=ADQL&FORMAT=csv" --data-urlencode "QUERY=select source_id,ra,dec,pmra,pmdec,phot_g_mean_mag as g,phot_bp_mean_mag as bp,phot_rp_mean_mag as rp,parallax from gaiadr3.gaia_source where 1=contains(point(ra,dec),circle(302.695073,41.813047,0.667)) and phot_g_mean_mag<16.5 and bp_rp>1" -o nbr.csv
