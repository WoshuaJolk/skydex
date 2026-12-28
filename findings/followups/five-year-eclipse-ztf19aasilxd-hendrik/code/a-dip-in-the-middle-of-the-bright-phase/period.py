"""Which orbital periods are left? No normal date may fall into an eclipse. Eclipse: 2019-02-20 (Gaia, first clear fade) to 2024-04-20."""
import numpy as np,pandas as pd
from astropy.time import Time
p=pd.read_csv('ps1.csv');p=p[p.psfFlux>0].obsTime.values;g=pd.read_csv('e_gaia.csv');g=g[g.mjd<58450].mjd.values
A,B=58534,60420
sets={'plates 1952, 1980, 1996':[34155.46,44480.45,50342.38],'without 1952':[44480.45,50342.38]}
for n,s in sets.items():
    D=np.r_[s,p,g,[57269.2,57545.3]];ok=[]
    for P in np.arange(1900,30000,5):
        k=np.ceil((A-34000)/P)+1;x=((D[:,None]+np.arange(1,k+1)*P)>A+60)&((D[:,None]+np.arange(1,k+1)*P)<B-60)
        ok.append(not x.any())
    P=np.arange(1900,30000,5)[ok]/365.25;br=np.where(np.diff(P)>.03)[0];e=np.r_[P[0],P[br+1]],np.r_[P[br],P[-1]];print(n,'allowed periods (years):',', '.join('%.1f-%.1f'%(a,b) for a,b in zip(*e)))
