"""Order of the two stars in Marquart (2026) fits of the 71 pairs that Gaia DR4 lists as two stars; needs code.tar.zst and validation.tar.zst of doi:10.5281/zenodo.25374000 unpacked in zen/x.  -> order_resolved.csv (here: resolved_pairs.csv)"""
import numpy as np,glob
from astropy.table import Table
t=Table.read('zen/x/gaia/selections/resolved_calib.ecsv'); D='zen/x/data/epoch_image/resolved_calib/'; R=[]; v=lambda x:float(np.nan_to_num(np.ma.filled(x,np.nan)))
import os
for r in t:
    a,b=(D+f"{k}/{r['target']}_joint.ecsv" for k in ('lin','quad'))
    if not (os.path.exists(a) and os.path.exists(b)): continue
    L,Q=Table.read(a)[0],Table.read(b)[0]; F=Q if (L['chi2']-Q['chi2'])/L['n_win']>.5 else L; s=1. if r['target']==r['source_id'] else -1.; c=np.cos(np.radians(r['dec_primary'])); u=F['tref']-2017.5
    e=s*(v(r['ra_diff'])*c*3.6e6+v(r['pmra_diff'])*u+.5*v(r['acceleration_ra_diff'])*u*u); n=s*(v(r['dec_diff'])*3.6e6+v(r['pmdec_diff'])*u+.5*v(r['acceleration_dec_diff'])*u*u)
    flip=np.hypot(F['dra*']+e,F['ddec']+n)<np.hypot(F['dra*']-e,F['ddec']-n); R.append(dict(source_id=int(r['target']),g=round(float(r['g']),2),dG_dr4=round(float(r['dg']),3),f=round(float(F['f']),4),dG_fit=round(-2.5*np.log10(float(F['f'])),3),rho=round(float(F['rho']),1),n_win=int(F['n_win']),chi2=float(F['chi2']),chi2_opp=float(F['chi2_opp']),rchi2=round(float(F['chi2']/F['dof']),2),flip=int(flip)))
T=Table(rows=R); T.sort('dG_dr4'); T['order_chi2']=T['chi2_opp']-T['chi2']; print(len(T),'flipped',T['flip'].sum(),'chi2_opp present',np.isfinite(T['chi2_opp']).sum())
T[T['dG_dr4']<1.0].pprint_all(); T.write('order_resolved.csv',overwrite=True)
