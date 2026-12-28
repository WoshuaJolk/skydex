import requests,io,pandas as pd
B='https://api.starglass.cfa.harvard.edu/public/dasch/dr7/';x=pd.read_csv('cat2.csv').iloc[0]
J=requests.post(B+'lightcurve',json=dict(refcat='apass',ref_number=int(x.ref_number),gsc_bin_index=int(x.gsc_bin_index)),timeout=80).json();open('plates_raw.csv','w').write('\n'.join(J))
d=pd.read_csv('plates_raw.csv',low_memory=False);print(len(d),d.magcal_magdep.notna().sum(),d.limiting_mag_local.describe())
