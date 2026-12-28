"""Instrument check with the reference pixels and the sky, folded light by turn, size of the orbit"""
import json,numpy as np,pandas as pd,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from robust import *
y=d[d.sector==98].sort_values('mjd');y=y[y.background<y.background.median()*2.5]
for c in('reference_pixels','background'):
    x=y[c].values/np.median(y[c]);q=hpf(grid(y.mjd.values,x)[1],2,-9,9);S=np.array([st(q,p) for p in PP]);print(c,'match after one turn %.2f, two turns %.2f; best period %.2f; share of periods better %.2f'%(cc(q,57),cc(q,114),PP[np.nanargmax(S)],np.nanmean(S>near(q))))
T0=None;t,f=raw(98);T,v=grid(t,f-wave(t,f,P));q=hpf(v,2,-.2,.05);TR=60992.87;ph=((T-TR)/P)%1;n=np.floor((T-TR)/P).astype(int)
print('turns',sorted(set(n)));B=20
for k in sorted(set(n)):print(k,[None if not (np.isfinite(q)&(n==k)&((ph*B).astype(int)==i)).any() else round(100*float(np.nanmedian(q[(n==k)&((ph*B).astype(int)==i)])),1) for i in range(B)])
M=np.array([[np.nanmedian(q[(n==k)&((ph*B).astype(int)==i)]) if (np.isfinite(q)&(n==k)&((ph*B).astype(int)==i)).any() else np.nan for i in range(B)] for k in sorted(set(n))]);print('median',np.round(100*np.nanmedian(M,0),1));print('turns with loss over 0.8%',[f'{int(np.nansum(M[:,i]<-.008))}/{int(np.isfinite(M[:,i]).sum())}' for i in range(B)])
out={}
for nm,lo,hi in(('a',0,3),('b',3,6),('c',6,12)):
    k=(n>=lo)&(n<hi)&np.isfinite(q);i=np.where(k)[0][::3];out[nm]=[[round(float(ph[j]),3),round(100*float(q[j]),2)] for j in i]
json.dump(out,open('plot.json','w'))
for m in(.5,.6):
    a=(m*(P/365.25)**2)**(1/3);print('mass %.1f: %.4f AU = %.1f solar radii; temperature %.0f K for R 0.85'%(m,a,a*215.03,3720*(.85/2/(a*215.03))**.5))
