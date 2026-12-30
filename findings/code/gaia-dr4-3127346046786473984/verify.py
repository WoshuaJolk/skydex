"""Recompute the reported contrasts from derived tables with Python 3, NumPy and pandas."""
from pathlib import Path
import numpy as np
import pandas as pd

def read(name):
    return pd.read_csv(Path(__file__).with_name(name+'.csv'))

def change(a,b):
    # The unit of resampling is a night, with replacement inside each window.
    rng=np.random.default_rng(3127)
    def draw(x):
        return np.median(rng.choice(np.asarray(x),(10000,len(x))),axis=1)
    delta=np.median(b)-np.median(a)
    bounds=np.quantile(draw(b)-draw(a),[.025,.975])
    print(len(a),len(b),round(delta,4),bounds.round(4))
    return delta

i=read('igaps')
print('IGAPS 2007 minus 2016, main and repeat, flux ratio, median of other sources')
x=i.rImag-i.rUmag
print(x.iloc[0],(i.rImag2-i.rUmag2).iloc[0],10**(.4*x.iloc[0]),x.iloc[1:].median())
z=read('direct')
a=read('alerts')
for band,fid in [('zg',1),('zr',2)]:
    sub=z[z.band==band]
    assert not sub.night.duplicated().any()
    print(band,'2019 to 2024, n1 n2 change and 95% resampling range')
    change(sub[sub.year==2019].mag,sub[sub.year==2024].mag)
    c=read('controls')
    print('field comparison median',c[c.band==band].control.median())
    dec=[a[(a.fid==fid)&(a.ym==str(y)+'-12')].magpsf_corr for y in [2024,2025,2026]]
    print('December medians', [round(v.median(),4) for v in dec])
    for m,n in [(0,1),(1,2),(0,2)]:
        change(dec[m],dec[n])
v=read('calcium')
g=v.groupby('visit')[['a850','a854','a866']].median()
print('Gaia spectra and visits',len(v),len(g))
rng=np.random.default_rng(3127)
vboot=np.nanmedian(g.values[rng.integers(len(g),size=(10000,len(g)))],axis=1)
print('median excess areas in nm and 95% visit resampling bounds')
print(g.median().values,np.nanpercentile(vboot,[2.5,97.5],axis=0))
s=read('infrared')
q=np.log(1.685/1.41)/np.log(1.885/1.41)
s['H']=s.peak/(s.left**(1-q)*s.right**q)
s['K']=s.k5/s.k3
for tag,d in s.groupby('aperture'):
    m=(d.x==64)&(d.y==224)
    assert m.sum()==1
    t=d[m].iloc[0]
    other=d[~m]
    print(tag,'H peak index, number as high, total',t.H,(other.H>=t.H).sum(),len(other))
    print('K 2.345/2.240 micron, field median, number as low',t.K,other.K.median(),(other.K<=t.K).sum())
