# Data for TIC 355971237, 66955501 and 83624200: tables of the three entries, Gaia DR4 orbits, brightness, speeds and positions
R=../../../../code
for k in 355971237 66955501 83624200; do mkdir -p p$k; cp $R/tic-$k-eclipse-timing/*.csv p$k/; done
mkdir -p ep ea; I="5311887291108314496 194303667638420992 429610017964782976"
python3 nss.py; python3 ep.py $I; python3 rv.py $I
for s in $I; do curl -s -m 100 -o ea/$s.csv "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$s&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"; done
