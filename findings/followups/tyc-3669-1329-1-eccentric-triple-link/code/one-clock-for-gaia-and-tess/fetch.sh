# Data: Gaia DR4 orbits, brightness and speeds (all stars); TESS light curves of TYC 3669-1329-1 (needs numpy, pandas, scipy, astropy, duckdb, requests)
mkdir -p ep t; echo 404926870968499072 2073575717651114752 2100093047575452032 2153210286812636544 2209124232664176640 4332553826118822912 5597548349098533632 > ids
python3 nss.py; python3 ep.py $(cat ids); python3 rv.py $(cat ids); python3 lcget.py
