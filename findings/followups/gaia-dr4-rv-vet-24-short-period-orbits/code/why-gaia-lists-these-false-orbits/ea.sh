#!/bin/bash
# Gaia DR4 position measurements of one star
[ -s ea/$1.csv ] || { curl -sL -m 90 -o ea/$1.part "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$1" && mv ea/$1.part ea/$1.csv; }
