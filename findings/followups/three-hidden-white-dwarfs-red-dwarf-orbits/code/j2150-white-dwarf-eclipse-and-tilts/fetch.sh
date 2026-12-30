#!/bin/sh
# Gaia DR4 visits, TESS, ZTF, ASAS-SN light curves, white dwarf tables and the entry's star table (about 3 minutes)
set -e
mkdir -p ep sp wd src
for t in EPOCH_ASTROMETRY EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE; do for s in 2374484527999034112 6843893501273424768 1144918507362353664; do
  curl -s -o ep/$t.$s "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=$t&ID=Gaia+DR4+$s"; done; done
python3 dls.py
curl -s -o ztf_J2150.json "https://db.ztf.snad.space/api/v3/data/latest/circle/full/json?ra=327.6136262&dec=-12.4697768&radius_arcsec=5"
A=https://asassn-v3.ifa.hawaii.edu/v3/stars
curl -s -o asas.csv "$A/162867412/lc?format=csv"
curl -s -o asas_J0037.csv "$A/39599297/lc?format=csv"
curl -s -o asas_J0925.csv "$A/14729765/lc?format=csv"
for m in 0.60 0.65 0.70; do curl -s -o wd/T_$m "https://www.astro.umontreal.ca/~bergeron/CoolingModels/Tables/Table_Mass_$m"; done
curl -s -o src/main_sequence.csv https://raw.githubusercontent.com/WoshuaJolk/skydex/main/findings/code/three-hidden-white-dwarfs-red-dwarf-orbits/main_sequence.csv
