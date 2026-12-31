"""Bright and faint levels of the star and the November 2022 drop, from ztf_nights.csv beside this script (ZTF field 592). Needs numpy and pandas."""
import os,numpy as np,pandas as pd
d=pd.read_csv(os.path.dirname(os.path.abspath(__file__))+'/ztf_nights.csv'); d=d[d.field==592]
W=dict(bright=[(59030,59516),(59700,59888),(60040,60124),(60390,60464),(60930,60970)],faint=[(58200,58930),(59520,59550),(59896,59912),(60135,60235),(60470,60820)])
L={}
for k,w in W.items():
    for c in 'gr':
        v=np.array([d[(d.band==c)&d.mjd.between(a,b)].corrected_mag.median() for a,b in w]); L[k,c]=v; print(k,c,v.round(3),'mean %.3f, scatter between periods %.3f'%(v.mean(),v.std(ddof=1)))
D={c:(L['faint',c].mean()-L['bright',c].mean(),np.hypot(L['faint',c].std(ddof=1),L['bright',c].std(ddof=1))/5**.5) for c in 'gr'}; q=D['r'][0]/D['g'][0]; print('step g %.3f +- %.3f, r %.3f +- %.3f, r/g %.2f +- %.2f'%(*D['g'],*D['r'],q,q*np.hypot(D['g'][1]/D['g'][0],D['r'][1]/D['r'][0])))
e=lambda x:1.25*x.std()/len(x)**.5
for c in 'gr':
    x=d[d.band==c]; a=x[x.mjd.between(59800,59892)].corrected_mag; b=x[x.mjd.between(59896,59912)].corrected_mag; print('November 2022, %s: %.3f +- %.3f mag (%d and %d images)'%(c,b.median()-a.median(),np.hypot(e(a),e(b)),len(a),len(b)))
x=d[(d.band=='r')&d.mjd.between(59928,59940)].corrected_mag; print('red, 15th to 27th December 2022: %.3f (%d images)'%(x.median(),len(x)))
