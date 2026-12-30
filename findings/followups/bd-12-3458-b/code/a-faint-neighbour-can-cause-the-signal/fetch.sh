#!/bin/sh
# BD-12 3458: speeds, Gaia epochs, 2MASS stars and VISTA images (about 0.5 GB)
set -e
curl -sf https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/bd-12-3458-b/radial_velocities.csv -o e_radial_velocities.csv
curl -s -H "Accept: application/json" "https://spectroscopy-webapp-pg.obsuksprd2.unige.ch/target/BD-123458/timeseries/radial-velocities" -o d_BD-123458.json
curl -s "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+3585205366015070080" -o epoch.csv
curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/246/out&-c=173.7089-13.2423&-c.rm=70&-out=RAJ2000,DEJ2000,Jmag,Hmag,Kmag&-out.max=5000&Kmag=<12.3" | grep -v "^#" | grep . > tm.tsv
mkdir -p im
for t in 14:08:19.320 14:11:26.320 14:11:26.593 14:11:03.800 14:12:04.467 14:12:13.853; do curl -s -o im/ADP.2014-10-22T$t.fits https://dataportal.eso.org/dataPortal/file/ADP.2014-10-22T$t; done
