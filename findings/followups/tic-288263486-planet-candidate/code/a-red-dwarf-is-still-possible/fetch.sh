#!/bin/sh
# TESS images (240 MB), ZTF light curves, Gaia photometry, speeds and spectra of both stars
set -e
mkdir -p tc
for p in "a 123.445619 -13.812977 5726424232983666560" "b 98.551121 -13.147528 2951971159017818880"; do set -- $p
  curl -sL "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=$2&dec=$3&y=13&x=13&units=px&product=SPOC" -o cut_$1.zip
  python3 -c "import zipfile; zipfile.ZipFile('cut_$1.zip').extractall('tc/$1')"
  curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$2+$3+0.0006&FORMAT=csv&BAD_CATFLAGS_MASK=32768" -o ztf_$1.csv
  for t in EPOCH_PHOTOMETRY EPOCH_PARAMETERS_RVS_SINGLE; do curl -s "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=$t&ID=Gaia+DR4+$4" -o $4_$t.csv; done
  curl -s "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&ID=Gaia+DR4+$4" -o $4.sp
done
