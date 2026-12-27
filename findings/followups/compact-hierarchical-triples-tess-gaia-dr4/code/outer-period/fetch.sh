#!/bin/bash
# fetch.sh <folder>: the public raw data. ASAS-SN allows a limited number of anonymous requests a day; keep the pauses.
set -e; O=$1; mkdir -p "$O"; A=generic-astro-client/1.0; B=https://asassn-v3.ifa.hawaii.edu/v3
Q='aperture=default&band=all&cols=lean&coverage=available&error_model=legacy&exclude_quality=0&fields=all&format=csv&rows=all'
for s in 128090153 $(tail -n +2 comps.csv | cut -d, -f1); do
  [ -s "$O/asassn_$s.csv" ] || { curl -sS -f -L --compressed -m 250 -A $A -o "$O/asassn_$s.csv" "$B/stars/$s/lc?$Q"; sleep 8; }; done
# The newest rows come from a live layer that sometimes does not answer; the header then says "unavailable". Delete such files and run again.
grep -L '^# live: {"status":"merged"' "$O"/asassn_*.csv | sed 's/^/no live rows: /' || true
curl -sS -f -A $A -o "$O/gaia_epoch.csv" "https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=Gaia+DR4+5859569185563267328&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv"
sleep 2; curl -sS -f -L -A $A -o "$O/s64.zip" "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=181.2259055&dec=-67.6664834&y=15&x=15&units=px&sector=64"
