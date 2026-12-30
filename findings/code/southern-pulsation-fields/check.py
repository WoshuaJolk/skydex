"""Search the two apertures sector by sector and locate the changing light."""
from pathlib import Path
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import least_squares
from collections import defaultdict
root=Path(__file__).resolve().parent
periods={238567713:[120.08,213.07],147520920:[126.80,134.58,141.32],15371183:[75.85,74.86,91.68,88.4]}
def read(f):
    return np.genfromtxt(root/f,names=True,delimiter=',',dtype=None,encoding='ascii')
def peaks(t,y):
    top=[]
    nyquist=.5/np.median(np.diff(t))
    for j in range(5):
        ls=LombScargle(t,y)
        f,w=ls.autopower(minimum_frequency=1.,maximum_frequency=min(100.,nyquist),samples_per_peak=9)
        k=w.argmax()
        top.append((1440/f[k],w[k]))
        y=y-ls.model(t,f[k])
    return np.array(top)
def locate(z):
    v=np.array([z["sin"],z["cos"]])
    k=np.argmax(np.hypot(*v))
    image=(v[:,k]/np.linalg.norm(v[:,k]))@v
    x,y=z['x'],z['y']
    def error(b):
        u,w,s,a,c=b
        return a*np.exp(-.5*((x-u)**2+(y-w)**2)/s**2)+c-image
    fit=least_squares(error,[x[k],y[k],.7,max(image),0],bounds=([-.65,-.65,.38,0,-np.inf],[4.65,4.65,1.3,np.inf,np.inf]))
    xy=np.c_[np.ones(len(z)),x,y]
    offset=np.r_[1,fit.x[:2]]@np.linalg.lstsq(xy,np.c_[z['east'],z['north']],rcond=None)[0]
    return offset[0],offset[1],1-np.var(fit.fun)/np.var(image)
def results():
    maps=read('maps.csv')
    out=[]
    for r in read('fields.csv'):
        tic,s=r['tic'],r['sector']
        h=read(f'{tic}_{s}.csv')
        one,two=[peaks(h['btjd'],h[k]) for k in ('small','large')]
        for p in periods[tic]:
            z=maps[(maps['tic']==tic)&(maps['sector']==s)&(abs(maps['period_min']-p)<.1)]
            loc=locate(z) if len(z) else (np.nan,np.nan,np.nan)
            def match(a):
                m=(abs(a[:,0]/p-1)<.003)&(a[:,1]>.005)
                return a[np.where(m)[0][0],0] if m.any() else np.nan
            out.append([tic,s,p,match(one),match(two),*loc])
    return np.array(out)
if __name__=='__main__':
    a=results()
    for p in np.unique(a[:,2]):
        z=a[a[:,2]==p]
        m=np.isfinite(z[:,3:5])
        good=(z[:,7]>.65)&m.any(axis=1)
        print(int(z[0,0]),p,len(z),'small,large,both',*m.sum(axis=0),m.all(axis=1).sum(),'map count and median offset',good.sum(),np.round(np.median(z[good,5:7],axis=0),2) if good.any() else '-')
    np.savetxt('recoveries.csv',a,delimiter=',',header='tic,sector,trial,small,large,east,north,fit',fmt=['%d','%d']+['%.6f']*6,comments='')
