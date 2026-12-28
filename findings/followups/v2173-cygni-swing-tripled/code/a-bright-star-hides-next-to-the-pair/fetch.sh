# Data for V2173 Cyg: tables of the entry, Gaia DR4 epoch astrometry; ctlget.py fetches the comparison pairs, pool.py the image flags
mkdir -p par ep ca
cp ../../../../code/v2173-cygni-swing-tripled/{gaia,dip_times,minimum_times,gaia_velocities}.csv par/
curl -s -m 90 -o EA.dat "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+1976448708737194112&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD"
