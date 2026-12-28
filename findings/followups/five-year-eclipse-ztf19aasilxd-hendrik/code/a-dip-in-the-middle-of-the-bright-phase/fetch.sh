#!/bin/sh
# Public data. e_gaia.csv is gaia.csv of the entry. Then: zget.py, zall.py, two.py z two.json, two.py zz two_all.json, curve.py, times.py, plates.py, period.py
R=273.23596; D=-14.54667; M=https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2
curl -s "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+$R+$D+0.0004&BAD_CATFLAGS_MASK=32768&FORMAT=CSV" -o ztf.csv
curl -s "https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?catalog=gaia_dr3_source&spatial=cone&radius=100&radunits=arcsec&objstr=$R+$D&outfmt=1&selcols=source_id,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,pmra,pmdec" -o field.tbl
curl -s "$M/detection.csv?ra=$R&dec=$D&radius=0.0004&pagesize=5000" -o ps1.csv
curl -s "$M/stack.csv?ra=$R&dec=$D&radius=0.0025&pagesize=200" -o ps1s.csv   # neighbour B, 1.55 arcsec west
curl -s "$M/mean.csv?ra=$R&dec=$D&radius=0.06&nDetections.gt=5&pagesize=20000&columns=%5BraMean,decMean,rMeanPSFMag,iMeanPSFMag,nr,ni%5D" -o ps1m.csv
python3 -c "import pandas as pd;p=pd.read_csv('ps1m.csv').rename(columns=dict(raMean='ra',decMean='dec',rMeanPSFMag='r',iMeanPSFMag='i'));p=p.where(p>-900);p[['ra','dec','r','i']].to_csv('ps1f.csv',index=False)"
for v in poss1_red poss2ukstu_red poss2ukstu_ir; do curl -s "https://archive.stsci.edu/cgi-bin/dss_search?v=$v&r=$R&d=$D&e=J2000&h=6&w=6&f=fits&c=none" -o dss_$v.fits; done
