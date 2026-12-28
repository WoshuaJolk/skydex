"""TIC 55093314: the two Gaia visits of 2014-12-14 inside a predicted dip, against all other visits of the star"""
import pandas as pd,numpy as np
d=pd.read_csv('ep/3757675687659638656.csv');P,T0=6.758549,3726.7374;t=(d.mjd-56999.5).values;h=((((t-T0)/P+.5)%1)-.5)*P*24;o=abs(h)>2
D={b:(1-d[b+'_flux']/np.nanmedian(d[b+'_flux'][o])).values*1000 for b in('g','bp','rp')};S=lambda x:1.48*np.nanmedian(abs(x-np.nanmedian(x)))
print('scatter out of dip, ppt: G %.1f BP %.1f RP %.1f; BP-G %.1f RP-G %.1f'%(S(D['g'][o]),S(D['bp'][o]),S(D['rp'][o]),S((D['bp']-D['g'])[o]),S((D['rp']-D['g'])[o])))
p=[i for i in range(len(t)-1) if t[i+1]-t[i]<.1 and o[i] and o[i+1]];x=np.array([D['g'][i+1]-D['g'][i] for i in p]);print(len(p),'pairs of visits 1.8 h apart: G changes by (scatter) %.1f, largest %.1f'%(S(x),abs(x).max()))
print('sorted G (ppt fainter than median), brightest 8:',np.sort(D['g'][o])[:8].round(1),'; faintest 8',np.sort(D['g'][o])[-8:].round(1))
for i in np.flatnonzero(~o):print('hour %.2f G %.1f BP %.1f RP %.1f'%(h[i],*[D[b][i] for b in('g','bp','rp')]),'BJD-2457000 %.4f'%t[i])
print('G error of the two',(d.g_flux_error/d.g_flux)[8:10].values*1000)
for lab,c in(('first',8),('second',9)):
    q=[(D[b][c]-26.3)/S(D[b][o]) for b in('g','bp','rp')];print(lab,'sigma from a full 26.3 ppt dip: G %.1f BP %.1f RP %.1f'%tuple(q),' from no dip: G %.1f BP %.1f RP %.1f'%tuple(D[b][c]/S(D[b][o]) for b in('g','bp','rp')))
