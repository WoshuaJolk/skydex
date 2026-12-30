"""Size of the twice-per-orbit wave where the red neighbour (24 arcsec) cannot get in: ZTF g, r and Gaia G, BP, RP. Same clock as K2."""
import csv,numpy as np
T0,F0,PH=9000.,2.045216,.16
def fit(t,y,e,grp,exp=0.):
    a=2*np.pi*(F0*(t-T0)-PH); S=np.array([[g==h for h in sorted(set(grp))] for g in grp],float); M=np.c_[np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a),S]; k=np.ones(len(t),bool)
    for _ in range(8):
        c=np.linalg.lstsq(M[k]/e[k,None],y[k]/e[k],rcond=None)[0]; r=(y-M@c)/e; s=1.4826*np.median(abs(r[k])); k=abs(r)<4*s
    C=np.linalg.inv((M[k]/e[k,None]).T@(M[k]/e[k,None]))*np.mean(r[k]**2); return c[:4]*1e3,np.sqrt(np.diag(C)[:4])*1e3,k.sum(),s
def show(n,r): c,e,k,s=r; print(f'{n:8s} n {k:4d} scatter/error {s:4.2f}  cos1 {c[0]:5.2f}±{e[0]:.2f} sin1 {c[1]:5.2f}±{e[1]:.2f} cos2 {c[2]:5.2f}±{e[2]:.2f} sin2 {c[3]:5.2f}±{e[3]:.2f}')
z=list(csv.DictReader(open('entry/ztf.csv')))
for b in('zg','zr','zi'):
    q=[r for r in z if r['filter']==b]; t=np.array([float(r['hjd_utc_minus_2450000'])+69.2/86400 for r in q]); m=np.array([float(r['mag']) for r in q]); y=10**(-.4*(m-np.median(m)))-1; e=np.array([float(r['error']) for r in q]); show('ZTF '+b,fit(t,y,e,[r['field'] for r in q]))
from astropy.time import Time
from astropy.coordinates import SkyCoord,get_body_barycentric; import astropy.units as u
g=list(csv.DictReader(open('gph.csv')))
for b in('g','bp','rp'):
    q=[r for r in g if r[b+'_flux'] and r[b+'_obs_time']]; tc=np.array([float(r[b+'_obs_time']) for r in q])+2455197.5; jd=tc-1.550519768e-8*(tc-2443144.5003725)-7.58e-10
    f=np.array([float(r[b+'_flux']) for r in q]); e=np.array([float(r[b+'_flux_error']) for r in q])/np.median(f); y=f/np.median(f)-1; e=np.hypot(e,.002); k=e<.05; show('Gaia '+b,fit(jd[k]-2450000,y[k],e[k],['a']*k.sum()))
