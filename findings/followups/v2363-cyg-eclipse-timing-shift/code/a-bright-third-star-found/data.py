"""V2363 Cyg: Gaia passes (position, brightness), Gaia and APOGEE speeds of the sharp lines, eclipse delays of the pair (from the entry)"""
import csv,numpy as np,pandas as pd,orbit;csv.field_size_limit(10**9)
R=list(csv.DictReader(open('EPOCH_ASTROMETRY.dat')));_a=orbit._arr
def passes():
    o=[]
    for r in R:
        if r['blended'].strip().lower()=='true' or not r['g_mag'].strip():continue
        d=orbit.reduce_epochs.__globals__;y,s=_a(r['centroid_pos_al'])[1:10],_a(r['centroid_pos_error_al'])[1:10];t,psi=_a(r['obs_time_tcb'])[1:10],_a(r['scan_pos_angle'])[1:10];fl=np.nan_to_num(_a(r['ccd_proc_flags'])[1:10],nan=-1).astype(int);u=np.array([x.strip().lower().startswith('t') for x in r['used_by_agis_al'].strip('()').split(',')])[1:10]
        ok=np.isfinite(y)&np.isfinite(s)&(s>0)&u
        if ok.sum()<4:continue
        ok&=abs(y-np.median(y[ok]))<5*max(1.4826*np.median(abs(y[ok]-np.median(y[ok]))),.05)
        w=1/s[ok]**2;m=(w*y[ok]).sum()/w.sum();sc=y[ok].std(ddof=1)/ok.sum()**.5;p=np.radians(psi[ok])
        o.append((2010+(np.sum(w*t[ok])/w.sum()+float(r['obs_time_bary_corr']))/86400e9/365.25,m,max(w.sum()**-.5,sc),np.arctan2(np.sin(p).mean(),np.cos(p).mean()),float(r['parallax_factor_al']),float(r['g_mag'])))
    a=np.array(sorted(o)).T;return dict(t=a[0]-2017.5,y=a[1],s=a[2],psi=a[3],f=a[4],g=a[5])
g=passes();tg=(g['t']+7.5)*365.25+2455197.5-2457000  # BTJD
rv=pd.read_csv('rv.csv');rv['obs_time_rv']-=1802.5;rv=rv[rv.rv_validity_flag&rv.radial_velocity.notna()]
oc=pd.read_csv('oc_fitset.csv')
p=pd.read_csv('ep/2133175393951494272.csv');tp=p.mjd.values-56999.5   # BTJD
fl=p.g_flux.values.astype(float);j=np.array([abs(tp-x).argmin() for x in tg]);dt=abs(tp[j]-tg);good=(dt<.02)&np.isfinite(fl[j])&(fl[j]>0);g={k:v[good] for k,v in g.items()};tg=tg[good];g['F']=fl[j][good]/np.nanmedian(fl)
