import pandas as pd,numpy as np
from astropy.coordinates import SkyCoord
n=pd.read_csv('nvss',sep='\t',comment='#',dtype=str).iloc[2:].reset_index(drop=True)
r=pd.read_csv('racs')
a=SkyCoord(n._RAJ2000.astype(float),n._DEJ2000.astype(float),unit='deg')
b=SkyCoord(r.ra,r.dec_corr,unit='deg')
d=a[:,None].separation(b).arcsec
g=(n._r.astype(float)<=60)&(n['S1.4'].astype(float)>=5)&(n.l_MajAxis.str.strip()=='<')&(n.l_MinAxis.str.strip()=='<')&(np.sort(a[:,None].separation(a).arcsec,axis=1)[:,1]>60)
print('eligible',g.sum(),'no match',sum(g&(d.min(axis=1)>10)),'multiple',sum(g&((d<10).sum(axis=1)>1)))
g=g&(d.min(axis=1)<=10)&((d<10).sum(axis=1)==1)
o=pd.DataFrame({'NVSS':n.NVSS.str.strip(),'NVSS_mJy':n['S1.4'].astype(float),'RACS':r.source_id.values[d.argmin(axis=1)],'RACS_mJy':r.total_flux.values[d.argmin(axis=1)],'match_arcsec':d.min(axis=1),'n45':(d<=45).sum(axis=1),'flag':r.flag.values[d.argmin(axis=1)],'code':r.s_code.values[d.argmin(axis=1)]})[g]
o['ratio']=o.RACS_mJy/o.NVSS_mJy
print(len(o),o.ratio.median(),o.sort_values('ratio').head(8).round(3).to_string(index=False))
o.to_csv('controls.csv',index=False)
s=o[(o.flag==0)&(o.n45==1)&(o.NVSS!='222830-250755')]
print('Unresolved, isolated neighbours:',len(s),'median and lowest ratios:',s.ratio.median(),s.ratio.min())
