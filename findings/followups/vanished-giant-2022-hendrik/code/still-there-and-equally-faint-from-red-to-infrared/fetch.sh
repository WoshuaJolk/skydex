#!/bin/sh
# Public data for 2MASS J17342287-3642504
R=263.59529; D=-36.71401
for c in spherex_dr1 spherex_qr3; do curl -s "https://irsa.ipac.caltech.edu/SIA?COLLECTION=$c&POS=circle+$R+$D+0.002&RESPONSEFORMAT=CSV&MAXREC=3000" -o $c.csv; done
python3 sph.py          # SPHEREx cutouts -> sp/
python3 pack.py 30      # keeps what is needed in pk/ and empties the cutouts (cat.txt: 2MASS stars with K<12.6)
mkdir -p dc; A=https://astroarchive.noirlab.edu/api/retrieve
curl -s $A/5f02e9381621556e4a8a52536b1da4c8/ -o dc/2017.fz; curl -s $A/72d81d0e6d3e49cc0c6dbd9f99110761/ -o dc/2024.fz; curl -s $A/57ac1fde3ebbfeb5b2ed3a274fcd62eb/ -o dc/2025.fz; curl -s $A/6e4b974397b5777c43bb068c6a5dade5/ -o dc/2019.fz; curl -s $A/cd17d40991a52dee54aa840d584a9288/ -o dc/2014.fz   # DECam r, about 350 MB each
python3 ccd.py 2014 2017 2019 2024 2025
curl -s "https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?catalog=gaia_dr3_source&spatial=cone&radius=100&radunits=arcsec&objstr=$R+$D&outfmt=1&selcols=source_id,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,pmra,pmdec" -o field.tbl
