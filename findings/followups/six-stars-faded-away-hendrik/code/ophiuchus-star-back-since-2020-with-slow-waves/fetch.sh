#!/bin/sh
# Public data for J173200.6-093946. e_gaia.csv is gaia.csv of the entry.
R=263.00261; D=-9.66288
curl -s "https://api.alerce.online/ztf/v1/objects/ZTF20aavdasu/lightcurve" -o al.json   # then al.py -> alerts.csv
curl -s "https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?catalog=gaia_dr3_source&spatial=cone&radius=100&radunits=arcsec&objstr=$R+$D&outfmt=1&selcols=source_id,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,pmra,pmdec,parallax,parallax_error" -o field_oph.tbl
curl -s "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra=$R&dec=$D&radius=0.06&nDetections.gt=5&pagesize=20000&columns=%5BraMean,decMean,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag,nr,ni%5D" -o ps1m_oph.csv
python3 -c "import pandas as pd;p=pd.read_csv('ps1m_oph.csv').rename(columns=dict(raMean='ra',decMean='dec',gMeanPSFMag='g',rMeanPSFMag='r',iMeanPSFMag='i'));p=p.where(p>-900);p[['ra','dec','g','r','i']].to_csv('ps1f.csv',index=False)"
for v in poss1_red poss1_blue poss2ukstu_red poss2ukstu_blue poss2ukstu_ir; do curl -s "https://archive.stsci.edu/cgi-bin/dss_search?v=$v&r=$R&d=$D&e=J2000&h=6&w=6&f=fits&c=none" -o dss_$v.fits; done
python3 zall.py oph $R $D 20.4   # ZTF images; the server was slow, the report uses the 74 r images that had arrived
