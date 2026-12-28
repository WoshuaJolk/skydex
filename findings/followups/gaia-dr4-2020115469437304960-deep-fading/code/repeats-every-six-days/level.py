"""Slow change of the normal brightness: star against 24 neighbours, same field, corrected with the neighbours"""
import pandas as pd,numpy as np,glob
T=2020115469437304960;S={}
for f in glob.glob('zc/*.csv'):
    d=pd.read_csv(f);d=d[(d.catflags==0)&d.filtercode.isin(['zg','zr'])];d['b']=d.filtercode.str[1];d=d[d.groupby('oid').oid.transform('size')>60];q=d.mjd<59470;d['m']=d.mag-d.oid.map(d[q].groupby('oid').mag.median());d['e']=(d.mjd*1000).round();S[int(f[3:-4])]=d
C=pd.concat([d.assign(i=i) for i,d in S.items() if i!=T]);C=C[abs(C.m)<.4];Z=C.groupby(['b','field','e']).m.agg(['median','size']);Z=Z[Z['size']>=10]['median'].rename('z')
for b in'gr':
    R={}
    for i,d in S.items():
        d=d[d.b==b].join(Z,on=['b','field','e'],how='inner');v=d.m-d.z;R[i]=[v[(d.mjd>a)&(d.mjd<c)].median() for a,c in((58100,58600),(58600,59000),(59000,59470),(59900,60120),(60120,60450),(60450,60800),(60800,61400))]
    K=np.array([v for i,v in R.items() if i!=T]);print(b,'star',np.round(R[T],3));print('  neighbours, typical spread',np.round(1.48*np.nanmedian(abs(K-np.nanmedian(K,0)),0),3),'largest change in the last period',np.round(np.sort(abs(K[:,-1]))[-4:],3))
