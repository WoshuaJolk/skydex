#!/bin/bash
# public data, no login needed
curl -sL -o epoch.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+6643589352010758400"
curl -s -H "Accept: application/json" -o d_HD181327.json "https://spectroscopy-webapp-pg.obsuksprd2.unige.ch/target/HD181327/timeseries/radial-velocities"
curl -s "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2bA/636/A74/rvbank&Name=HD181327&-out.all&-out.max=500" > rvb.tsv
