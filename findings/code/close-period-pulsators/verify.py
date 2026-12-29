"""Offline, Python 3.10+, numpy, pandas, scipy, astropy, matplotlib, Pillow.
dt is days from JD 2459200 TDB (approximate heliocentric to barycentric
conversion for ZTF). dmag is median-subtracted per series, magerr in mag.
day identifies an observing day. Each target CSV includes Gaia neighbors.
For the first star we also include the ZTF series at that neighbor position.
Neighbor ZTF times are heliocentric, sufficient for the power comparison.
"""
import os
for key in ['OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS']:
    os.environ[key]='1'
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from io import BytesIO

root=Path(__file__).resolve().parent
stars=['4199204403066120704','1830094365239852928']

def trig(t,f):
    r=2*np.pi*f*t
    return np.c_[np.cos(r),np.sin(r)]

def peak(t,y,e,start):
    ls=LombScargle(t,y,e)
    step=.2/np.ptp(t)
    freq=np.arange(start,100,step)
    pw=ls.power(freq,method='fast',assume_regular_frequency=True)
    top=np.argpartition(pw,-20)[-20:]
    k=top[np.argmax(ls.power(freq[top],method='cython'))]
    f=freq[k]
    return minimize_scalar(lambda u:-ls.power(u,method='cython'),
        bounds=(f-1.4*step,f+1.4*step),method='bounded',options={'xatol':1e-10}).x

def project(d,f):
    t=d.dt.to_numpy()
    y=d.dmag.to_numpy()
    e=d.magerr.to_numpy()
    offsets=pd.get_dummies(d.series,dtype=float).values
    X=np.column_stack([offsets]+[trig(t,j*f) for j in [1,2,3]])
    coeff=np.linalg.lstsq(X/e[:,None],y/e,rcond=None)[0]
    return t,y,e,X,y-X@coeff

def trim(d,f):
    if d.band.iloc[0]=='G':
        return d
    z=project(d,f)[-1]
    scale=1.4826*np.median(abs(z-np.median(z)))
    return d[abs(z-np.median(z))<max(.06,5*scale)]

def recover(d):
    t=d.dt.to_numpy()
    f=peak(t,d.dmag.to_numpy(),d.magerr.to_numpy(),.05)
    def score(u):
        _,_,e,_,res=project(d,u)
        return np.sum((res/e)**2)
    w=.4/np.ptp(t)
    f=minimize_scalar(score,bounds=(f-w,f+w),method='bounded',
                      options={'xatol':1e-10}).x
    t,_,e,_,res=project(trim(d,f),f)
    return f,peak(t,res,e,3)

def test(d,f,g):
    d=trim(d,f)
    t,y,e,X,res=project(d,f)
    Q=np.linalg.qr(X/e[:,None])[0]
    V=trig(t,g)/e[:,None]
    H=np.linalg.qr(V-Q@(Q.T@V))[0]
    days,idx=np.unique(d.day,return_inverse=True)
    a=np.zeros((len(days),2))
    np.add.at(a,idx,H*(res/e)[:,None])
    observed=np.sum(a.sum(axis=0)**2)
    rng=np.random.default_rng(9456)
    hits=0
    for _ in range(10):
        signs=2.*rng.integers(0,2,(1000,len(days)),dtype=np.int8)-1
        hits+=np.count_nonzero(np.sum((signs@a)**2,axis=1)>=observed-1e-10)
    return (hits+1)/10001

def fit_pair(d,f,g,equal=False):
    t,y,e,X,res=project(trim(d,f),f)
    A=np.column_stack([X,trig(t,g),trig(t,2*f-g)])
    w=np.ones(len(t)) if equal else 1/e
    b=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0]
    return 2000*np.linalg.norm(b[-4:].reshape(2,2),axis=1)

fig,axes=plt.subplots(2,3,figsize=(11,5.65),sharex=True)
for i,s in enumerate(stars):
    data=pd.read_csv(root/(s+'.csv'))
    curves={b:d.sort_values('dt') for b,d in data[data.source=='target'].groupby('band')}
    peaks={b:recover(d) for b,d in curves.items()}
    f,g=peaks['G'][0],peaks['zr'][1]
    print(s,'separation in cycles/day',abs(f-g))
    for j,(band,label) in enumerate(zip(['G','zg','zr'],['Gaia G','ZTF g','ZTF r'])):
        d=curves[band]
        split=len(d)//2
        print(band,'blind periods (min)',np.round(1440/np.array(peaks[band]),6),
              'fixed p (all, early, late)',[round(test(b,f,g),5) for b in (d,d.iloc[:split],d.iloc[split:])],
              'secondary and mirror (mmag)',fit_pair(d,f,g).round(2),
              'equal weights',fit_pair(d,f,g,True).round(2))
        t,_,e,_,res=project(trim(d,f),f)
        phase=(t*g)%1
        bins=12 if len(t)<150 else 18
        groups=pd.DataFrame({'mmag':-1000*res,'k':np.floor(phase*bins)}).groupby('k').mmag
        m=groups.mean()
        ax=axes[i,j]
        ax.errorbar((m.index+.5)/bins,m,yerr=groups.sem(),fmt='o',ms=4,
                    color=['#344963','#007566','#ae4820'][j],capsize=2)
        ax.axhline(0,color='#94a3b8',lw=.7)
        ax.set_title(label+'   '+str(len(t))+' points',fontsize=10,loc='left')
        ax.set(xlim=(0,1),xticks=[0,.25,.5,.75,1])
        ax.spines[['right','top']].set_visible(False)
        if not j:
            ax.set_ylabel('Residual (mmag)')
        if i==1:
            ax.set_xlabel('Phase')
    for (src,band),d in data[data.source!='target'].groupby(['source','band']):
        print(src,band,'fixed secondary p',round(test(d,f,g),5))
    fig.text(.035,.95-.465*i,'Gaia DR4 '+s+'    |    '+format(1440/g,'.4f')+' min after removing the main wave',weight='bold',fontsize=12)
fig.subplots_adjust(top=.86,bottom=.11,left=.08,right=.98,wspace=.25,hspace=.76)
buf=BytesIO()
fig.savefig(buf,format='png',dpi=140)
dest=root.parents[1]/'assets'/root.name/'figure.webp'
dest.parent.mkdir(exist_ok=True,parents=True)
Image.open(buf).convert('RGB').save(dest,quality=88)
