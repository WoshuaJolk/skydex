# Data for KIC 7879399 (Gaia DR4 2105626305482465280), its neighbour and the red giant
mkdir -p t ea ep
g(){ curl -sL -m 120 -o t/$1.fits "https://archive.stsci.edu/missions/tess/tid/s$2/0000/0001/5838/9967/tess$3-s$2-0000000158389967-$4-s_lc.fits"; }
g 14 0014 2019198215352 0150; g 54 0054 2022190063128 0227; g 82 0082 2024223182411 0278
curl -sL -m 120 -o t/kep.txt "https://keplerebs.villanova.edu/data/?k=7879399.00&cadence=lc&data=data"
for s in 2105626305482465280 2105626309783226880; do curl -s -m 90 -o ea/$s.csv "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$s&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"; done
python3 ep.py 2105626305482465280 2105626309783226880 2105626305485622784
curl -sG -m 90 'https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves' --data-urlencode 'POS=CIRCLE 287.12464 43.60018 0.0008' -d 'BANDNAME=g,r&FORMAT=csv&BAD_CATFLAGS_MASK=32768' -o ztf.csv
