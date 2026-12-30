#!/bin/bash
# ZTF J0526+5934: Gaia DR4, ZTF and Pan-STARRS DR2 (catalogue and single images)
curl -s -o gph.csv "https://gea.esac.esa.int/data-server/data?FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=Gaia+DR4+282679289838317184"
curl -s -o ztf.csv "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+81.543403+59.579252+0.0005&BAD_CATFLAGS_MASK=32768&FORMAT=CSV"
curl -s -o ps1.csv "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra=81.543403&dec=59.579252&radius=0.0008&pagesize=5000"
curl -s -o warps.txt "https://ps1images.stsci.edu/cgi-bin/ps1filenames.py?ra=81.543403&dec=59.579252&filters=grizy&type=warp"
python tap.py near.csv "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',81.543403,59.579252,0.045)) AND phot_g_mean_mag<19"
python warp.py 200
