import numpy as np,pandas as pd,near
from scipy.ndimage import gaussian_filter
from scipy.optimize import least_squares
from astropy.coordinates import SkyCoord; import astropy.units as u
for k in ('QZVul','J0637','GUMus'):
    Z=np.load(f'tables/stack_{k}.npy'); gg=np.arange(-20,21)*1.44
    yy,xx=np.meshgrid(gg,gg,indexing='ij')
    def fit(S):
        m=np.hypot(xx,yy)<14; f=lambda p:(p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[3]**2)+p[4]-S)[m]
        return least_squares(f,[S[18:23,18:23].mean(),0,0,5,0],bounds=([0,-9,-9,2.5,-9],[99,9,9,9,9])).x
    Z=Z-np.median(Z,axis=(1,2))[:,None,None]; p=fit(Z.mean(0)); J=np.array([fit(np.delete(Z,i,0).mean(0)) for i in range(len(Z))]); n=len(Z); se=np.sqrt((n-1)/n*((J-J.mean(0))**2).sum(0))
    print(k,f'stack offset E={-p[1]:+.2f}+-{se[1]:.2f} N={p[2]:+.2f}+-{se[2]:.2f} arcsec (jackknife over {n} plates) fwhm={2.35*p[3]:.1f}')
for k in near.POS:
    a=pd.read_csv(f'tables/cat_{k}_apass.csv'); g=near.load(k); i,s,_=SkyCoord(a.ra_deg.values*u.deg,a.dec_deg.values*u.deg).match_to_catalog_sky(SkyCoord(g.ra.values*u.deg,g.dec.values*u.deg))
    for lo,hi in((13,14.5),(14.5,16),(16,17.5)):
        m=(s.arcsec<1.5)&a.stdmag.between(lo,hi)&(a.mag_flag==0); d=g.B.values[i][m]-a.stdmag[m]; print(k,lo,hi,m.sum(),f'GaiaB-APASS {d.median():+.2f} sd {1.48*(d-d.median()).abs().median():.2f} colour {a.color[m].median():.2f}')
