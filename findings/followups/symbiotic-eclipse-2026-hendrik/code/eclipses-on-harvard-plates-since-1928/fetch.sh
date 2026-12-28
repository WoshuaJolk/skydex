#!/bin/sh
# ASAS-SN Sky Patrol V3, Pan-STARRS detections. e_ztf_g.csv is ztf_g.csv of the entry. Plates: python3 dfetch.py, then praw.py (makes cat2.csv, dl/, plates_raw.csv)
mkdir -p p
curl -s "https://asassn-v3.ifa.hawaii.edu/v3/stars/73307294/lc?format=csv" -o v3.csv
curl -s "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra=257.22754&dec=-23.09439&radius=0.004&pagesize=8000&columns=\[objID,ra,dec,filterID,obsTime,psfFlux,psfFluxErr,psfQfPerfect\]" -o p/symbiotic-eclipse-2026-hendrik.csv
