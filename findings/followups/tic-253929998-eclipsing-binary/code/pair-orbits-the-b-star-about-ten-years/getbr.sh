#!/bin/bash
# 20 bright stars near the target; a file counts only when the transfer finished
mkdir -p brt
get(){ [ -s brt/$1.csv ] || { curl -sf -m 240 -o brt/$1.part "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+$1" && mv brt/$1.part brt/$1.csv; }; }
export -f get
tail -n +2 near.csv | sort -t, -k4 -g | cut -d, -f1 | tr -d '\r' | grep -v 6601089375009046528 | head -20 | xargs -P5 -I{} bash -c 'get {}'
