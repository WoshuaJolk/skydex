#!/bin/sh
# Gaia DR4 transit table, known planets, TOI and CTOI lists, about 2500 QLP light curves (1 GB) and Gaia brightness measurements (slow, about 20 minutes)
set -e
python3 tap.py vpt.csv "SELECT v.*,g.ra,g.dec,g.phot_g_mean_mag,g.bp_rp,g.parallax FROM gaiadr4.vari_planetary_transit AS v JOIN gaiadr4.gaia_source AS g USING (source_id)"
curl -s "https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv" -o toi.csv
curl -s "https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv" -o ctoi.csv
curl -s -G "https://exoplanetarchive.ipac.caltech.edu/TAP/sync" --data-urlencode "format=csv" --data-urlencode "query=select pl_name,ra,dec,pl_orbper,pl_orbpererr1,pl_tranmid,pl_trandur,pl_rade,tran_flag from pscomppars where tran_flag=1" > nea.csv
curl -s https://skydex.org/llms.txt -o llms.txt
curl -sL https://arxiv.org/e-print/2612.03385 -o p.tgz
mkdir -p p lc ep
tar -xzf p.tgz -C p
python3 tic2.py
python3 tic3.py
python3 dl.py
python3 dlK.py
