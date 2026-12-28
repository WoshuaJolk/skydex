import csv,numpy as np
from ecl import P0,T0,fade
p=(865.455,59025.531,.437*np.sin(np.radians(40.4)),.437*np.cos(np.radians(40.4)),.0307,.0743,.70)
R=[r for r in csv.DictReader(open('ps1.csv')) if float(r['psfQfPerfect'])>.95 and float(r['psfFlux'])>0]
for f,b in zip('12345','griGG'):
    x=[(float(r['obsTime']),-2.5*np.log10(float(r['psfFlux']))+8.9,-2.5*np.log10(max(1e-9,float(r['apFlux'])))+8.9,float(r['distance'])*3600) for r in R if r['filterID']==f]
    if not x:continue
    x=np.array(sorted(x));m=np.median(x[:,1]);print('grizy'[int(f)-1],len(x),round(m,3))
    for t,a,ap,d in x:
        k=((t-p[1])/p[0]+.1)%1-.1;print('  %.3f psf %+.3f ap %.3f phase %.3f model %.3f'%(t,a-m,ap,k,fade(np.array([t]),b,p,1.)[0]))
