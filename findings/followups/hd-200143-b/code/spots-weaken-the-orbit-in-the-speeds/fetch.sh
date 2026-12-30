#!/bin/bash
# public data, no login needed
set -e
mkdir -p sp lc zen
python3 lst.py > lst.txt
awk -F, 'NR>1&&$5>5{print $6}' lst.csv | tr -d '\r"' | while read i; do curl -sfL -o "sp/$(echo $i | tr : _).fits" "https://dataportal.eso.org/dataPortal/file/$i"; done
curl -sf -o ea.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+6780311973656466560"
curl -sfL -o zen/s.zip "https://zenodo.org/records/25633601/files/HD_200143_supplement.zip?download=1"
python3 -c "import zipfile; zipfile.ZipFile('zen/s.zip').extractall('zen')"
M="https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP"
for s in 0001 0027 0028 0068; do f=hlsp_tess-spoc_tess_phot_0000000092626505-s${s}_tess_v1_lc.fits; curl -sfL -o lc/$f "$M/tess-spoc/s$s/target/0000/0000/9262/6505/$f"; done
f=hlsp_qlp_tess_ffi_s0095-0000000092626505_tess_v01_llc.fits; curl -sfL -o lc/$f "$M/qlp/s0095/0000/0000/9262/6505/$f"
echo 8.6 > spin.val
