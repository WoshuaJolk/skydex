"""Prints the numbers quoted on the page, from the CSV files beside this script. Needs numpy and pandas."""
import os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); c=pd.read_csv(H+'/neighbours.csv')
for (e,b),x in c.groupby(['event','band'],sort=False):
    t=x[x.sep_arcsec<1.8].iloc[0]; o=x[x.sep_arcsec>1.8]; m=o.change.median()
    print(f'{e}, {b}: star {t.change:+.3f} +- {t.err:.3f} mag; {len(o)} neighbours, middle {m:+.3f}, typical spread {1.4826*(o.change-m).abs().median():.3f}, as large as the star: {(o.change>=t.change).sum()}; corrected {t.change-m:+.3f}')
g=pd.read_csv(H+'/gaia_dr4_transits.csv'); g['year']=2018+(g.mjd-58119)/365.25
print('Gaia transits',len(g),'%.2f to %.2f'%(g.year.min(),g.year.max()))
for a,b in ((2015.14,2015.15),(2015.17,2015.18),(2015.38,2015.8),(2015.8,2020.1)):
    x=g[(g.year>a)&(g.year<b)]; print(f'Gaia G {a} to {b}: {x.g_mag.median():.3f} ({len(x)} transits)')
