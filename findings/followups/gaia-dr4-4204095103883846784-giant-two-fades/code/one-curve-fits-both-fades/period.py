"""Shorter periods, length of the two fades, and ASAS-SN"""
import io,contextlib,numpy as np,pandas as pd
with contextlib.redirect_stdout(io.StringIO()):
    from same import *
P=q.x[0];c0=59168.;print('interval %.1f; deepest part of the 2020 curve MJD %.0f'%(P,t0[T.argmax()]))
use=nw
def fit(f,fixbe=1.1):
    pr=lambda b,t,S,A:A*np.interp(c0+(t+S-c0)/f,t0,T)*(lam['r']/lam[b])**fixbe
    return min((least_squares(lambda p:np.array([(m-pr(b,t,*p))/e for b,t,m,e in use]),[s,1.]) for s in(2300,2320,2336,2350,2370)),key=lambda r:r.cost)
S=[(f,2*fit(f).cost) for f in np.arange(.7,1.51,.05)];print('length ratio 2014/2020: chi2',[(round(f,2),round(c,1)) for f,c in S])
a=pd.read_csv('asassn.csv');a=a[(a.quality==0)&(a.detected==1)].copy();a['t']=a.bjd-2400000.5
for b in 'Vg':
    d=a[a.band==b];d=d.assign(k=np.round(d.t/20));g=d.groupby('k').agg(t=('t','mean'),m=('mag','median'),n=('mag','size'));g=g[g.n>3];n=g.m.median();print(b,'median %.2f, scatter of 20-day medians %.3f, last %.0f'%(n,g.m.std(),d.t.max()));print('  ',[(int(t),round(m-n,2)) for t,m in zip(g.t,g.m)])
z=pd.read_csv('ztf_dr24_photometry.csv');zr=z[z.band=='r'];print('ZTF r',zr.heliocentric_mjd.min(),zr.heliocentric_mjd.max())
A=[('ZTF r',t,m-off) for t,m in R]+[('Gaia G',t,m) for t,m in zip(pd.read_csv('gaia_visits.csv').mjd,M['G']-nb['G'][0])]
ps=pd.read_csv('ps1.csv');ps=ps[(ps.psfQfPerfect>.85)&(ps.psfFlux>0)];nor={1:16.85,2:15.1,3:13.6,4:12.595,5:12.24}
A+=[('PS1 '+' grizy'[int(f)],t,-2.5*np.log10(x)+8.9-nor[int(f)]) for t,f,x in zip(ps.obsTime,ps.filterID,ps.psfFlux)]
for n in range(1,9):
    p=P/n;bad=[]
    for nm,t,m in A:
        w='rG'.find(nm[-1]);l={'ZTF r':'r','Gaia G':'G'}.get(nm);L_=lam[l] if l else {'g':481.,'r':617.,'i':752.,'z':866.,'y':962.}[nm[-1]]
        j=[np.interp(t+k*p,t0,T,left=0,right=0) for k in range(-40,41)];e=max(j)*(lam['r']/L_)**1.1
        if e>1.2:bad.append((nm,t,e,m))
    miss=[x for x in bad if x[3]<.4*x[2]];print('period %.0f d: %d points where a fade over 1.2 mag is due, %d show none; first %s'%(p,len(bad),len(miss),[(x[0],int(x[1]),round(x[2],1),round(x[3],1)) for x in miss[:3]]))
from astropy.time import Time
for f in(.5,1,2):
    j=t0[T>f];print('2020 fade over %.1f mag in r: %.0f to %.0f (%d d); next %s to %s'%(f,j[0],j[-1],j[-1]-j[0],*[Time(x+P,format='mjd').iso[:10] for x in j[[0,-1]]]))
print('next middle',Time(c0+P,format='mjd').iso[:10],'previous',Time(c0-2*P,format='mjd').iso[:10])
for Mt in(1,2,4):print('total mass %d: a = %.1f au = %.0f Rsun'%(Mt,(Mt*(P/365.25)**2)**(1/3),215*(Mt*(P/365.25)**2)**(1/3)))
