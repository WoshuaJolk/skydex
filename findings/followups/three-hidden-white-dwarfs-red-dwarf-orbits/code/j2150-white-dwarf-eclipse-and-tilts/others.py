# the same blue-light eclipse test for J0037 and J0925, with ASAS-SN; planted eclipses, and the coolest white dwarf that would show
import sys,shutil,json,numpy as np
import asas
from geo import geo
O=json.load(open('rv.json'))
def tab(M):
    o=[]
    for l in open(f'wd/T_{M:.2f}').read().splitlines()[2:]:
        try: v=[float(z) for z in l.split()]
        except ValueError: break
        if o and v[0]<=o[-1][0]: break
        o.append(v)
    return np.array(o)
h=open('wd/T_0.65').read().splitlines()[1].replace('log g','logg').split(); cg=[i for i,z in enumerate(h) if z=='g'][0]; cv=h.index('V')
import csv
from rv import *
orig=open
for n,plx,M in(('J0037',40.53,.60),('J0925',26.28,.65),('J2150',25.84,.65)):
    o=O[n]; asas.P,asas.Ta=o['P'],o['Ta']; D=geo(n,o)['dur']; fn='asas.csv' if n=='J2150' else f'asas_{n}.csv'; asas.open=lambda p,*a,fn=fn:orig(fn if p=='asas.csv' else p,*a)
    for band,col in(('g',cg),('V',cv)):
        t,f,e,c=asas.data(band)
        if len(t)<500: print(n,band,len(t),'points: too few'); continue
        mg=np.median([float(r['mag']) for r in csv.DictReader(l for l in orig(fn) if l[0]!='#') if r['band']==band and r['detected']=='1']); A,s,k,p=asas.clean(t,f,e,c); t,f=t[k],f[k]; st=4/1440/o['P']; sh=np.arange(-4,5)*st; tr=lambda ff,q:max(((x[0]/x[1],100*x[0],100*x[1]) for x in asas.scan(t,ff,s,A,q+sh,D*.9))); a=tr(f,.75); N=np.array([tr(f,q)[1] for q in np.arange(.03,1,.03) if abs(q-.75)>.07]); T=tab(M); lim=a[1]+2*max(a[2],N.std()); dep=100*10**(-.4*(T[:,col]+5*np.log10(100/plx)-mg)); te=np.interp(lim,dep[np.argsort(dep)],T[np.argsort(dep),0])
        print('%s %s: %d points, mag %.2f, orbit %.0f times; deepest dip within 16 min of the expected time %.2f +- %.2f %%; same at %d other phases: median %.2f, max %.2f %%; dip plus 2 errors %.2f %% = light of a white dwarf of %.0f K (3500 K: coolest in the table); 5000 K would give %.1f %%'%(n,band,len(t),mg,np.ptp(t)/o['P'],a[1],a[2],len(N),np.median(N),N.max(),lim,te,np.interp(5000,T[:,0],dep)))
