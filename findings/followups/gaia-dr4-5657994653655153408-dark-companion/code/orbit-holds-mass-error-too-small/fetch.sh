# orbit rows, star list, raw star tracking and visit spectra
python3 ctlq.py; python3 mk.py
mkdir -p zip npz
for k in 2091067362782109440 5657994653655153408 6338423851089642752 772129433561390976 838400126104355456; do curl -s -m 100 -o zip/$k.EPOCH_ASTROMETRY.zip "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$k&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"; done
python3 pull.py 0 1
