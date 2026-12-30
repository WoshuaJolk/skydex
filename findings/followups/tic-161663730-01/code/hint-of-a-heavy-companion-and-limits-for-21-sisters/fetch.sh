#!/bin/sh
# spectra and speeds from Gaia DR4 (90 files, slow: about 15 minutes); targets.json lists all stars
set -e
mkdir -p sp
python3 dl.py
