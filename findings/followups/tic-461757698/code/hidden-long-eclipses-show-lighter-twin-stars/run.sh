#!/bin/bash
# numpy, scipy, astropy, pillow, exoplanet-core; 4 cores, about 5 minutes with the downloads (180 MB, kept in ./data)
# tracks.csv is supplied; to rebuild it: pip install cosmic-popsynth && python3 tracks.py
set -e
cd "$(dirname "$0")"
python3 fetch.py
python3 phot.py > phot.txt
python3 fit.py > fit.txt
python3 mass.py > mass.txt
python3 checks.py > checks.txt
python3 figures.py
python3 earlier.py > earlier.txt
