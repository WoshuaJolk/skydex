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

print('2015 to 2019')
contrast(g[g.year==2015].g_mag,g[g.year==2019].g_mag)
# Both XP channels require gate 4, processing flag 7168, information flag 0,
# no masked samples and full monotonic coverage of sample coordinates 4 to 53.
# The difference of band medians and the median of daily colours differ.
# The article quotes the latter, which preserves the pairing of the two channels.
s=read('spectra')
a=s[s.g_mag<=17.3]
b=s[s.g_mag>=17.65]
print('Matched spectra, G and instrumental colour')
for k in ['g_mag','colour']:
    contrast(a[k],b[k])
def band_change(f):
    return -2.5*np.log10(f.bp_sum).median()+2.5*np.log10(f.rp_sum).median()
print('Difference of band medians',band_change(b)-band_change(a))
assert len(s)==47 and abs(band_change(b)-band_change(a)-.019)<.002
print(read('comparison').groupby('filter').change.agg(['count','median']))
s=read('sky')
for group in [s,s[s['flags']==0]]:
    print(group.groupby(['year','filter']).mag_psf.median())
