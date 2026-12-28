"""Old brightness of the star (Pan-STARRS) against the clear level of 2022 (ZTF g), tied by neighbour stars"""
import pandas as pd,numpy as np,warnings;warnings.filterwarnings('ignore')
from scipy.spatial import cKDTree
RA,DE=351.810471,30.738785;xy=lambda r,d:np.c_[(r-RA)*np.cos(np.radians(DE))*3600,(d-DE)*3600]
p=pd.read_csv('ps1_field.csv');p=p[(p.psfFlux>0)&(p.psfQfPerfect>.85)].copy();p['m']=8.9-2.5*np.log10(p.psfFlux);p['b']=p.filterID.map({1:'g',2:'r',3:'i',4:'z',5:'y'});p['t']=p.obsTime
M=p.pivot_table(index='objID',columns='b',values='m',aggfunc='median');C=p.groupby('objID').agg(ra=('ra','median'),dec=('dec','median'));S=M.join(C).dropna(subset=['g','r','i']).reset_index();S=S[(S.g<20)&(S.g>14.5)].reset_index(drop=True);S['c']=S.g-S.r;X=xy(S.ra,S.dec);me=np.hypot(*X.T)<1.5;T=cKDTree(X);print('Pan-STARRS stars',len(S),'target',S[me].round(3).to_string())
z=pd.read_csv('ztf_field_g.csv');z=z[(z.catflags==0)&(z.mjd<59900)].rename(columns={'mjd':'t','mag':'m'});z['b']='g'
import os
Z=[z]
if os.path.exists('ztf_field_r.csv') and os.path.getsize('ztf_field_r.csv')>2000:q=pd.read_csv('ztf_field_r.csv');q=q[q.catflags==0].rename(columns={'mjd':'t','mag':'m'});q['b']='r';Z.append(q)
z=pd.concat(Z);out=[];cs=float(S.c[me].iloc[0])
for nm,D in(('PS1',p),('ZTF',z)):
    d,i=T.query(xy(D.ra,D.dec));D=D.assign(i=i)[d<1.5]
    for b,x in D.groupby('b'):
        for q,v in x.groupby(np.round(x.t/(12 if nm!='ZTF' else 60))):
            u=v.groupby('i').m.median();h=u.index.values;y=u.values-S[b].values[h];k=~me[h]&(S[b].values[h]<18.5)&(S.c.values[h]<1.3)&np.isfinite(y)
            if k.sum()<8 or not me[h].any():continue
            A=np.c_[np.ones(len(h)),S.c.values[h]-cs]
            if nm=='PS1':A=A[:,:1]
            w=k.copy()
            for _ in range(6):c=np.linalg.lstsq(A[w],y[w],rcond=None)[0];r=y-A@c;s=1.48*np.median(abs(r[w]));w=k&(abs(r)<3*max(s,.005))
            # change of the star relative to its Pan-STARRS median, and the error from neighbours of like brightness
            out.append((nm,b,v.t[v.i.isin(np.flatnonzero(me))].mean(),u[np.flatnonzero(me)[0]]-(c[0]),s,s/w.sum()**.5,int(w.sum())))
O=pd.DataFrame(out,columns='survey band mjd mag scatter zero stars'.split());O['year']=2000+(O.mjd-51544.5)/365.25;O=O.sort_values(['band','mjd']);O.round(4).to_csv('level.csv',index=False);print(O.round(3).to_string())
