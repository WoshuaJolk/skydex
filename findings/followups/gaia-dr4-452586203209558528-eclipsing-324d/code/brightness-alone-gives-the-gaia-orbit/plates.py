"""Harvard plates (DASCH DR7), 1897-1989: the eclipses a century ago?"""
import numpy as np,pandas as pd
d=pd.read_csv('dasch_raw.csv',low_memory=False);d['m']=pd.to_numeric(d.magcal_magdep,errors='coerce');d['lim']=pd.to_numeric(d.limiting_mag_local,errors='coerce');d=d[d.date_jd.notna()]
k=d[d.m.between(14,16.5)&(d.magcal_local_rms<.35)].copy();print('all',len(d),'measured',len(k),'median',k.m.median(),'scatter',1.4826*np.median(abs(k.m-k.m.median())));k['r']=k.m-k.groupby('series').m.transform('median');k=k[k.groupby('series').m.transform('size')>=5];sc=1.4826*np.median(abs(k.r));print(k.groupby('series').size().to_dict(),'scatter',sc);t=k.date_jd.values-2400000.5;r=np.clip(k.r.values,-.7,.9)
print('years',np.histogram(1858.88+t/365.25,[1880,1900,1910,1920,1930,1940,1950,1960,1990]))
def st(P,A=58891.32,B=58788.68,h=4.):
    a=abs((t-A+P/2)%P-P/2)<h;b=abs((t-B+P/2)%P-P/2)<h;return a,b
a,b=st(323.82);print('A',a.sum(),np.median(r[a]) if a.any() else 0,r[a].round(2),'B',b.sum(),np.median(r[b]) if b.any() else 0,r[b].round(2))
Ps=np.arange(322.6,325.0,.01);z=[]
for P in Ps:
    a,b=st(P);m=a|b;z.append(((r[m].mean()-r[~m].mean())*np.sqrt(m.sum()) if m.sum()>4 else 0,m.sum()))
z=np.array(z);i=np.argsort(-z[:,0])[:12];print([(round(Ps[j],2),round(z[j,0]/r.std(),2),int(z[j,1])) for j in i]);g=np.random.default_rng(2)
def mx(r):
    o=[]
    for P in Ps[::2]:
        a,b=st(P);m=a|b;o.append((r[m].mean()-r[~m].mean())*np.sqrt(m.sum()) if m.sum()>4 else 0)
    return max(o)/r.std()
print('shuffled',np.round(np.sort([mx(g.permutation(r)) for _ in range(100)])[[50,84,95]],2))
