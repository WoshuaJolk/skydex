# star list, Gaia source rows, visit spectra and visit brightness (needs a clone of the Skydex repository in ../repo)
python3 dhlist.py; python3 src.py; python3 mk.py; python3 pull.py 0 1
mkdir -p ep; python3 ep.py 4758540850179081472 5497420498065431424 5275600796032214144
