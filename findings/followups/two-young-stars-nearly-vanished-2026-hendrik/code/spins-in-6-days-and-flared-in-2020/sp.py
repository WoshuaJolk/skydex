import pandas as pd,numpy as np,glob
from astropy.timeseries import LombScargle
S={}
for f in glob.glob('zc/*.csv'):
    d=pd.read_csv(f)
    if len(d)<80:print('empty',f);continue
    d=d[(d.catflags==0)&d.filtercode.isin(['zg','zr'])];d['b']=d.filtercode.str[1];d=d[(d.mjd<60960)];d=d[d.groupby('oid').oid.transform('size')>30];d['m']=d.mag-d.groupby('oid').mag.transform('median');d['e']=(d.mjd*1000).round();S[f[3:-4]]=d
C=pd.concat([d.assign(i=i) for i,d in S.items() if i!='star']);C=C[abs(C.m)<.4];Z=C.groupby(['b','field','e']).m.agg(['median','size']);Z=Z[Z['size']>=8]['median'].rename('z');F=np.arange(1/40,2.2,1/2700/6);R=[]
def nights(i,b):
    d=S[i];d=d[d.b==b].join(Z,on=['b','field','e'],how='inner');d['m']=d.m-d.z;return d.groupby(d.mjd.round()).agg(t=('mjd','mean'),m=('m','median'))
for i in S:
    o=[i];p=1
    for b in'gr':
        n=nights(i,b).astype(float)
        if len(n)<40:o+=[len(n),0,0,0];continue
        v=n.m-n.m.rolling(21,center=True,min_periods=6).median();k=v.notna()&(abs(v)<4*1.48*v.abs().median());q=LombScargle(n.t[k],v[k]).power(F);j=q.argmax();o+=[len(n),round(n.m.std(),3),round(1/F[j],4),round(q[j],3)];p=p*q
        if i=='star':
            u=[]
            for a in np.argsort(-q)[:400]:
                if all(abs(F[a]-x)>.003 for x in u):u.append(F[a])
            print(b,[(round(1/x,3),round(float(q[np.argmin(abs(F-x))]),3)) for x in u[:6]],'amp',round(np.sqrt(2*q[j])*v[k].std(),3))
            print('  years',[(y,int(s.sum()),round(n.m[s].median(),2),round(n.m[s].quantile(.05),2),round(n.m[s].quantile(.95),2)) for y in range(2018,2026) for s in [(n.t>58119+365.25*(y-2018)-150)&(n.t<58119+365.25*(y-2018)+215)] if s.sum()>4])
    o+=[round(1/F[p.argmax()],4),round(p.max(),4)] if np.ndim(p) else [0,0];R.append(o)
print(pd.DataFrame(R,columns='id ng sg Pg pg nr sr Pr pr Pgr pgr'.split()).sort_values('pgr',ascending=False).to_string(index=False))
