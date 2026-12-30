#!/bin/sh
# HD 17230: speeds, Gaia tables and Keck images
set -e
curl -sf https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/hd-17230-b/radial_velocities.csv -o e_radial_velocities.csv
curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJS/255/8/table6&CPS=17230&-out.max=300" | grep -v "^#" > cls.tsv
curl -s "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+25488745411919360" -o epoch.csv
python3 tap.py dr4.csv "SELECT * FROM gaiadr4.gaia_source WHERE source_id IN (25488745411919360,25488745411919488)"
mkdir -p im
for n in 20110830.50918 20110830.50958 20110830.51008 20110830.51068 20110830.51117 20110830.51155 20141013.32900 20141013.33016 20141013.33098 20141013.33176; do
  h=$(grep "^N2.$n" koa.csv | sed 's/.*,//'); curl -sL -o im/N2.$n.fits "https://koa.ipac.caltech.edu/cgi-bin/getKOA/nph-getKOA?filehand=$h"
done
