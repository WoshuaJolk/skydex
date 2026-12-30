from pathlib import Path
import numpy as np
import pandas as pd

def read(name):
    return pd.read_csv(Path(__file__).with_name(name+'.csv'))


def contrast(a,b):
    rng=np.random.default_rng(29)
    def draw(x):
        return np.median(rng.choice(x,(10000,len(x))),axis=1)
    print(len(a),len(b),np.median(b)-np.median(a),np.quantile(draw(b)-draw(a),[.025,.975]))
g=read('daily')
q=g.dropna(subset=['colour'])
a=q[q.g_mag<=q.g_mag.median()]
b=q[q.g_mag>q.g_mag.median()+.25]
print('Bright and faint days, change and central 95% resampling range in G, then BP minus RP')
for k in ['g_mag','colour']:
    contrast(a[k],b[k])

z=read('ground')
print('Exposures, minimum comparison count and number over 0.4 mag',len(z),z['size'].min(),sum(z.dm>.4))
print(z.nlargest(2,'dm'))
assert len(z)==93 and sum(z.dm>.4)==8 and abs(b.colour.median()-a.colour.median()-.178)<.001
