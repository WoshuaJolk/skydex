"""Recompute the period comparison from the supplied time series. Python 3, numpy, scipy, astropy."""
import os
for key in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import csv
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
root=Path(__file__).resolve().parent

def rows(name):
    with (root/name).open(encoding='utf8') as stream:
        return list(csv.DictReader(stream))

def peak(t,y,err=None):
    t=t-t[0]
    ls=LombScargle(t,y,dy=err)
    step=1/(6*np.ptp(t))
    grid=np.arange(.002,30,step)
    po=ls.power(grid,method='fast',assume_regular_frequency=True)
    ix=np.where((po[1:-1]>po[:-2])&(po[1:-1]>po[2:]))[0]+1
    best=ix[np.argsort(-po[ix])[:10]]
    opts=[minimize_scalar(lambda v:-ls.power(v,method='cython'),
          bounds=(grid[k]-step,grid[k]+step),method='bounded',
          options={'xatol':1e-10}) for k in best]
    return min(opts,key=lambda r:r.fun).x

def design(t,f):
    a=t*f*2*np.pi
    return np.column_stack((np.ones(len(t)),np.cos(a),np.sin(a)))

def validate(t,y,e,f):
    t=t-np.floor(t[0])
    bins=np.floor(t)
    loss=base=0
    for group in np.array_split(np.unique(bins),4):
        test=np.isin(bins,group)
        tr=~test
        fb=peak(t[tr],y[tr],e[tr])
        X=design(t,fb)
        c=np.linalg.lstsq(X[tr]/e[tr,None],y[tr]/e[tr],rcond=None)[0]
        mu=np.average(y[tr],weights=e[tr]**-2)
        a=np.sum(((y[test]-X[test]@c)/e[test])**2)
        b=np.sum(((y[test]-mu)/e[test])**2)
        print('  withheld block: training period %.6f min, gain %.2f%%'%(1440/fb,100*(1-a/b)))
        assert abs(fb-f)*np.ptp(t[tr])<1 and a<b
        loss+=a
        base+=b
    print('  pooled held-out gain %.2f%%'%(100*(1-loss/base)))

def night_test(t,y,f):
    # Conditional check at one Gaia frequency. Preserve all within-night spacings.
    rng=np.random.default_rng(2701)
    n=2000
    day,ind=np.unique(np.floor(t),return_inverse=True)
    z=np.exp(2j*np.pi*f*t)
    def sums(v):
        a=np.zeros(len(day),complex)
        np.add.at(a,ind,v)
        return a
    z1,z2,zy=sums(z),sums(z*z),sums(z*(y-y.mean()))
    h=np.exp(2j*np.pi*rng.random((n+1,len(day))))
    h[0]=1
    a,b,c=h@z1,(h*h)@z2,h@zy
    xx=(len(t)+b.real)/2-a.real**2/len(t)
    yy=(len(t)-b.real)/2-a.imag**2/len(t)
    xy=b.imag/2-a.real*a.imag/len(t)
    gain=(yy*c.real**2+xx*c.imag**2-2*xy*c.real*c.imag)/(xx*yy-xy**2)
    print('  day phase shifts matching or beating reference at fixed frequency:',np.sum(gain[1:]>=gain[0]),'of',n)


def check(target):
    label=target['label']
    f=1440/float(target['period_min'])
    print(label,'reference period',target['period_min'])
    for path in sorted(root.glob(label+'_*.csv')):
        band=path.stem.split('_')[-1]
        if band=='phase':
            continue
        t,y,e=np.loadtxt(path,delimiter=',',skiprows=1,usecols=(0,1,2),unpack=True)
        if band=='G':
            e=np.maximum(e,.5*np.median(e))
        else:
            e=None
        ls=LombScargle(t-t[0],y,e)
        fb=peak(t,y,e)
        print(' ',band,len(t),'blind %.6f min, power at reference %.4f, within 1/span:'%(1440/fb,ls.power(f)),abs(fb-f)*np.ptp(t)<1)
        if band.startswith('S'):
            continue
        half=[1440/peak(t[j],y[j],None if e is None else e[j]) for j in [slice(0,len(t)//2),slice(len(t)//2,None)]]
        print('  halves (min)',np.round(half,6))
        if band=='G':
            assert abs(fb-f)*np.ptp(t)<1
            print('  power at classifier frequency %.4f'%ls.power(float(target['gaia_ls_per_day'])))
            validate(t,y,e,f)
        else:
            night_test(t,y,f)
            c=np.linalg.lstsq(design(t-t[0],f),y,rcond=None)[0]
            print('  sinusoidal peak-to-peak %.4f mag'% (2*np.linalg.norm(c[1:])))
            for fs in (f-1.00273791,f,f+1.00273791):
                opt=minimize_scalar(lambda v:-ls.power(v),bounds=(fs-.0003,fs+.0003),method='bounded',options={'xatol':1e-10})
                print('  local %.6f min power %.4f'%(1440/opt.x,-opt.fun))
            if label=='J1322' and band=='ztfr':
                print('  G power at ZTF r peak %.4f, r window %.4f'%(g.power(fb),abs(np.mean(np.exp(2j*np.pi*(fb-f)*(t-t[0]))))**2))
        if band=='G':
            g=ls
if __name__=='__main__':
    for r in rows('catalog.csv'):
        check(r)



