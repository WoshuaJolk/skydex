"""Local reproduction of the fixed-frequency comparison and the Gaia blind peak."""
from pathlib import Path
import csv
import numpy as np
from astropy.timeseries import LombScargle
from astropy.time import Time
from scipy.optimize import minimize_scalar
root=Path(__file__).resolve().parent
meta=next(csv.DictReader((root/'target.csv').open()))
f=float(meta['gaia_frequency'])
f2=float(meta['tdb_frequency'])
alt=float(meta['test_frequency'])
t,y,e=np.loadtxt(root/'gaia.csv',delimiter=',',skiprows=1,unpack=True)
e=np.maximum(.5*np.median(e),e)
u=Time(t+2455197.5,format='jd',scale='tcb').tdb.jd-2457000
assert abs(f*np.ptp(t)/np.ptp(u)-f2)<1e-9
L=LombScargle(t,y,e)
freq,p=L.autopower(minimum_frequency=.002,maximum_frequency=30,samples_per_peak=8,method='fast')
ix=np.where((p[1:-1]>p[2:])&(p[1:-1]>p[:-2]))[0]+1
def refine(k):
    v=minimize_scalar(lambda z:-L.power(z),bounds=(freq[k-1],freq[k+1]),method='bounded',options={'xatol':1e-10})
    return -v.fun,v.x
power,fb=max(refine(k) for k in ix[np.argsort(-p[ix])[:12]])
assert abs(fb-f)*np.ptp(t)<.01
A=np.c_[np.ones(len(t)),np.cos(2*np.pi*u*f2),np.sin(2*np.pi*u*f2)]
c=np.linalg.lstsq(A/e[:,None],y/e,rcond=None)[0]
def phase(c):
    return (np.arctan2(c[-1],c[-2])/(2*np.pi))%1
print('Gaia N, blind minutes, power, phase',len(t),1440/fb,power,phase(c))
print('test period (min)',1440/alt)
def reduce(a):
    cc,cs,ss,cy,sy=a.sum(axis=0)
    d=np.array([cy,sy])
    co=np.linalg.solve([[cc,cs],[cs,ss]],d)
    return co,co@d
rows=list(csv.DictReader((root/'tess.csv').open()))
for label in ['pixel','circle']:
    group=[r for r in rows if r['aperture']==label]
    assert [int(r['sector']) for r in group]==list(map(int,meta['sectors'].split()))
    n=np.array([int(r['n']) for r in group])
    def matrix(prefix):
        return np.array([[float(r[prefix+k]) for k in ['cc','cs','ss','cy','sy']] for r in group])
    a,b=matrix('f_'),matrix('alt_')
    co,h=reduce(a)
    print(label,len(group),n.sum(),'N x power, Gaia and other',h,reduce(b)[1],
          'phase',phase(co),'lag',((phase(co)-phase(c)+.5)%1)-.5)
    if len(group)>2:
        rng=np.random.default_rng(812)
        z=a[:,3]+1j*a[:,4]
        obs=abs(z.sum())
        exceed=0
        for _ in range(100):
            simulated=abs(np.exp(2j*np.pi*rng.random((1000,len(z))))@z)
            exceed+=np.count_nonzero(simulated>=obs)
        print('sector phase rotations, exceedances per 100000',exceed)
        print('min power ratio after removing one sector',min(reduce(np.delete(a,i,0))[1]/reduce(np.delete(b,i,0))[1] for i in range(len(a))))
        for lo,hi in [(27,39),(61,69),(87,98)]:
            sel=np.array([lo<=int(r['sector'])<=hi for r in group])
            x,q=reduce(a[sel])
            print(lo,hi,'N x power, phase',q,phase(x))
    else:
        for i,r in enumerate(group):
            print(label,r['sector'],'blind minutes',r['peak_min'],'power at the two periods',reduce(a[[i]])[1]/n[i],reduce(b[[i]])[1]/n[i])

