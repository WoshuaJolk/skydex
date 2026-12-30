#!/bin/sh
# ExoFOP TOI list, planets with eccentricities, Gaia DR3 stars, list of light curves (dur.py downloads them)
set -e
curl -s "https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv" -o toi.csv
curl -s -G "https://exoplanetarchive.ipac.caltech.edu/TAP/sync" --data-urlencode "format=csv" --data-urlencode "query=select pl_name,pl_orbper,pl_rade,pl_bmasse,pl_orbeccen,pl_orbeccenerr1,pl_orbeccenerr2,pl_orbeccenlim,st_rad,st_age from pscomppars where pl_orbper<5 and pl_rade<6" > ecc.csv
python3 tap.py ms.csv "SELECT TOP 3000 source_id,parallax,phot_g_mean_mag,bp_rp,ruwe,phot_bp_mean_mag FROM gaiadr3.gaia_source WHERE parallax>12 AND parallax_over_error>100 AND bp_rp BETWEEN 1.20 AND 1.60 AND ruwe<1.2 AND random_index<400000000"
python3 list.py
mkdir -p lc sp
