#!/bin/sh
# ZTF DR light curve, Pan-STARRS DR2 detections of the field, AllWISE and NEOWISE single exposures (the last one can take minutes)
RA=298.25607; DE=26.02030
curl -sL "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$RA+$DE+0.0004&BAD_CATFLAGS_MASK=32768&FORMAT=CSV" -o ztf.csv
curl -s "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra=$RA&dec=$DE&radius=0.012&pagesize=50000&columns=\[objID,ra,dec,filterID,obsTime,psfFlux,psfFluxErr,psfQfPerfect\]" -o psn.csv
G="https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?spatial=cone&radius=3&radunits=arcsec&objstr=$RA+$DE&outfmt=1"
curl -s "$G&catalog=allwise_p3as_mep&selcols=mjd,w1mpro_ep,w1sigmpro_ep,w2mpro_ep,w2sigmpro_ep" -o mep.tbl
curl -s -m 900 "$G&catalog=neowiser_p1bs_psd&selcols=mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w1sat,w2sat" -o neowise.tbl
