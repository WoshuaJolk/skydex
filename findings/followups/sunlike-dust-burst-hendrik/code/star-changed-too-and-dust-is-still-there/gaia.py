"""Gaia G, BP, RP by half year for the star and 20 stars of the same colour and brightness"""
import pandas as pd,numpy as np,glob
ID='5482220265207188096';Y=lambda m:2000+(m-51544.5)/365.25;O={}
for f in glob.glob('ep/*.csv'):
    d=pd.read_csv(f)
    if len(d)<20:continue
    d['h']=(Y(d.mjd)*2).round()/2
    for b in('g','bp','rp'):
        x=d[f'{b}_flux'];x=x/x.median();x[abs(x-1)>.15]=np.nan;O[b,f[3:-4]]=x.groupby(d.h).median()
for b in('g','bp','rp'):
    a=pd.DataFrame({k[1]:v for k,v in O.items() if k[0]==b});s=a.pop(ID);s=s/a.median(axis=1);r=a.div(a.median(axis=1),axis=0);print(b,'half years; star; spread of',a.shape[1],'comparison stars');print(pd.DataFrame(dict(star=s/s.max(),spread=1.48*(r-1).abs().median(axis=1),n=a.count(axis=1))).round(4).T.to_string());v=(r.max()-r.min());print('  full range: star %.4f; comparison stars sorted'%(s.max()-s.min()),np.sort(v.values).round(4)[-8:])
