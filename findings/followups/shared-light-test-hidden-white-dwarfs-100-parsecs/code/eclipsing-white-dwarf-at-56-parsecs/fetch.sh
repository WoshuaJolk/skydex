#!/bin/sh
# tables of the entry, Gaia visits, TESS, ASAS-SN (slow, limited to 25 requests a minute), white dwarf tables
set -e
mkdir -p src ep tess tc lc wd
U=https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/shared-light-test-hidden-white-dwarfs-100-parsecs
for f in orbits_100pc position_orbits main_sequence white_dwarf_models light_curves; do curl -s -o src/$f.csv $U/$f.csv; done
curl -s -o src/an.py $U/analyze.py
(cd src; python3 an.py) > entry.txt
# from the Gaia archive (TAP), for all source_id in src/orbits_100pc.csv with periods below 25 days:
#   nss.csv  SELECT * FROM gaiadr4.nss_two_body_orbit
#   gs.csv   SELECT * FROM gaiadr4.gaia_source
#   nb.csv   gaiadr3.gaia_source within 0.017 deg of 319.18906 -25.78723, with the separation as "sep"
python3 dlg.py
python3 dlt.py
python3 dlc.py
python3 dla.py
for m in 0.55 0.60; do curl -s -o wd/T_$m "https://www.astro.umontreal.ca/~bergeron/CoolingModels/Tables/Table_Mass_$m"; done
