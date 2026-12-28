import pandas as pd,numpy as np
d=pd.read_csv('ctl_raw.csv').drop_duplicates(['APOGEE','JD']);d=d[d.APOGEE!='2M19284187+4117263'];my=np.array([[float(x) for x in l.split('\t')] for l in open('apo.txt')]);my=my[my[:,3]==1]
o=[];res=[]
for i,g in d.groupby('APOGEE'):
    t=(g.JD.values-2456780)/365.25;v=g.VHelio.values;e=np.hypot(g.e_RV.values,.1)
    if len(g)<15 or (g.JD<2456700).sum()<3:continue
    A=np.c_[np.ones(len(t)),t];w=1/e;c=np.linalg.lstsq(A*w[:,None],v*w,rcond=None)[0];r=v-A@c;C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))
    o.append((i,len(g),c[1],C[1,1]**.5,r.std(),g.Teff.median()));res.append(pd.DataFrame(dict(id=i,JD=g.JD,r=v-np.median(v),s=r.std())))
o=pd.DataFrame(o,columns='id n slope err scatter teff'.split());o.to_csv('ctl_slopes.csv',index=False);q=o[o.scatter<.4];print(len(o),'stars,',len(q),'steady');print(q.slope.describe().round(3),'1.48 MAD',(1.4826*abs(q.slope-q.slope.median()).median()).round(3),'largest',q.slope.abs().sort_values().tail(6).round(2).tolist());print('hot steady (>6000 K)',q[q.teff>6000].slope.round(2).tolist())
R=pd.concat(res);R=R[R.s<.4];m=R.groupby('JD').r.agg(['median','size']);print('night offsets of the instrument',m[m['size']>10]['median'].describe().round(3))
