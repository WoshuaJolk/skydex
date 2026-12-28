#!/bin/sh
# Public data for 2MASS J06102282-6040072
R=92.59512; D=-60.66867; G="https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?spatial=cone&radunits=arcsec&objstr=$R+$D&outfmt=1"
curl -s "$G&catalog=neowiser_p1bs_psd&radius=3&selcols=ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w1rchi2,w2rchi2,cc_flags,qual_frame,qi_fact,saa_sep,moon_masked" -o neo.tbl
curl -s "$G&catalog=neowiser_p1bs_psd&radius=420&selcols=ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w1rchi2,w2rchi2,cc_flags,allwise_cntr,w1mpro_allwise,w2mpro_allwise&constraints=w1mpro+between+12.8+and+14.3+and+w2sigmpro+%3C+0.2" -o nbr.tbl
curl -s "$G&catalog=allwise_p3as_mep&radius=3&selcols=ra,dec,mjd,w1mpro_ep,w1sigmpro_ep,w2mpro_ep,w2sigmpro_ep" -o mep.tbl
# Gaia DR4 visits of the star and 20 comparison stars -> ep/
mkdir -p ep; python3 ep.py 5482220265207188096 $(cat ids.txt)
# ASAS-SN: find each star with https://asassn-v3.ifa.hawaii.edu/v3/stars/cone?ra=..&dec=..&r=30, then /v3/stars/<id>/lc?format=csv
# the star is ASAS-SN 110186307 -> as.csv; the first 10 of ids.txt -> n<Gaia id>.csv (one by one, with pauses)
python3 tget.py         # TESS cutouts -> tc/
for c in spherex_dr1 spherex_qr3; do curl -s "https://irsa.ipac.caltech.edu/SIA?COLLECTION=$c&POS=circle+$R+$D+0.002&RESPONSEFORMAT=CSV&MAXREC=3000" -o $c.csv; done
python3 sph.py          # SPHEREx cutouts -> sp/
python3 pack.py 30      # keeps what is needed in pk/
