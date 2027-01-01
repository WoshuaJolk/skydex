"""Binned SPHEREx spectrum of J1621 with the best giant and dwarf library spectra averaged over the same measurements."""
import io,os,contextlib,numpy as np,pandas as pd
with contextlib.redirect_stdout(io.StringIO()): import spxfit as s
q=s.q; x=np.log(q.lam.values/1.6); R=[]
for t in ('M3III_HD39045','M3V_Gl388'):
    m=s.model(t,q.lam.values,q.dlam.values,1600); k=np.isfinite(m); e=np.hypot(q.e,.03*q.f.median()).values
    for _ in range(3): a=(m[k]*q.f.values[k]/e[k]**2).sum()/(m[k]**2/e[k]**2).sum(); k=k&(np.abs(q.f.values-a*m)<4*e)
    R.append(a*m)
q=q.assign(g=R[0],d=R[1]); out=[]
for a,z in zip(s.b[:-1],s.b[1:]):
    k=q[(q.lam>=a)&(q.lam<z)]
    if len(k)<2: continue
    w=1/k.e**2; m=(k.f*w).sum()/w.sum(); k=k[np.abs(k.f-m)<4*k.e]; w=1/k.e**2; W=w.sum(); f=lambda c:(k[c]*w).sum()/W if k[c].notna().all() else np.nan
    out.append((f('lam'),f('f'),max(W**-.5,k.f.std()/len(k)**.5),len(k),f('g'),f('d')))
pd.DataFrame(out,columns='wavelength_um flux_ujy error_ujy n giant_m3 dwarf_m3'.split()).to_csv('spherex_spectrum.csv',index=False,float_format='%.4g')
