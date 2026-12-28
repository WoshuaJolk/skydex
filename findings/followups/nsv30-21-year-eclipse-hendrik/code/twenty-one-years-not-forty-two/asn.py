"""ASAS-SN nights: V and g"""
import pandas as pd,numpy as np,sys
def nights(f):
    d=pd.read_csv(f,comment='#');d=d[(d.aperture==d.aperture.min())&(d.detected==1)&(d.mag_err<.25)];d['mjd']=d.bjd-2400000.5
    o=[]
    for b,k in d.groupby('band'):
        k=k.copy();cam=k.groupby('camera').mag.transform('median');n=k.groupby([k.mjd.round(),'camera']).agg(t=('mjd','mean'),m=('mag','median'),n=('mag','size')).reset_index(drop=False);n['b']=b;o.append(n)
    return pd.concat(o)
if __name__=='__main__':
    n=nights('v3.csv');print(n.groupby(['b','camera']).m.agg(['size','median']))
    for b,k in n.groupby('b'):
        q=k.groupby((k.t//15)*15).m.agg(['median','size']);print(b,' '.join(f'{int(t)}:{m:.2f}({s})' for t,m,s in q.itertuples()))
