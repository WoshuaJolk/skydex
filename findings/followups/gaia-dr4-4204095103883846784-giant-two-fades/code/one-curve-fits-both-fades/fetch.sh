# WISE measurements of the star and its neighbours (needed only for neigh.py)
curl -s -m 110 "https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?catalog=neowiser_p1bs_psd&spatial=cone&radius=300&radunits=arcsec&objstr=284.004832+-7.508659&outfmt=1&selcols=ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags" -o neigh.tbl
