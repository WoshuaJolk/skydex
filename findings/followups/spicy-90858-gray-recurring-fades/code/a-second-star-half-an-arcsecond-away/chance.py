"""How likely is an unrelated star that close?"""
import numpy as np
from two import RA,DE,G
r=np.hypot((RA-281.2247226)*np.cos(np.radians(8.538)),DE+8.5381123)*3600
for g in(19.5,20,20.5):n=((r>1)&(r<60)&(G<g)).sum();print('stars brighter than G %.1f within 1 arcmin: %d, chance of one within 0.6 arcsec %.1f%%'%(g,n,100*n*(.6/60)**2))
g=np.genfromtxt('gaia_visits.csv',delimiter=',',names=True);x=(g['bp_flux']+g['rp_flux'])/g['g_flux'];y=25.6874-2.5*np.log10(g['g_flux'])
for lo,hi in((16,17.5),(17.5,18.6),(18.6,20)):k=(y>lo)&(y<hi)&(x<9);print('Gaia visits with G %.1f to %.1f: n %d, (BP+RP)/G = %.2f'%(lo,hi,k.sum(),np.median(x[k])))
