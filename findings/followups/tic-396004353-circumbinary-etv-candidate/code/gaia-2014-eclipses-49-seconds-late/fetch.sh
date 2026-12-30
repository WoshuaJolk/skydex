#!/bin/bash
# TIC 396004353: 2-minute TESS data, Gaia DR4 brightness, ASAS-SN, ASAS-3; and the clock stars
mkdir -p lc ctl
for f in tess2019112060037-s0011-0000000396004353-0143 tess2019140104343-s0012-0000000396004353-0144 tess2021118034608-s0038-0000000396004353-0209 tess2021146024351-s0039-0000000396004353-0210 tess2023124020739-s0065-0000000396004353-0259 tess2023153011303-s0066-0000000396004353-0260 tess2025154050500-s0093-0000000396004353-0290 tess2026005125623-s0099-0000000396004353-0300 tess2026033082000-s0100-0000000396004353-0302 tess2026060005000-s0101-0000000396004353-0303; do curl -sL -o lc/$f-s_lc.fits "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/$f-s_lc.fits"; done
curl -s -o gph.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=Gaia+DR4+5790285036556643072"
curl -s -o v3.csv "https://asassn-v3.ifa.hawaii.edu/v3/stars/120993329/lc?format=csv"
curl -sL -o asas3.txt "http://www.astrouw.edu.pl/cgi-asas/asas_cgi_get_data?140155-7513.6,asas3"
python ctlget.py
