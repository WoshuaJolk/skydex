from pathlib import Path
import numpy as np
import sys
from astropy.timeseries import BoxLeastSquares, LombScargle
root=Path(__file__).resolve().parent
t,y,e=np.loadtxt(root/'visits.csv',delimiter=',',skiprows=1).T
ref=833.405678/1440.
def box(ii,freq):
    model=BoxLeastSquares(t[ii],-y[ii],e[ii])
    z=model.power(1/freq,np.arange(15.,91.,5.)/1440,oversample=10)
    i=np.argmax(z.power)
    p,score,d,mid,depth=[z[k][i] for k in ['period','power','duration','transit_time','depth']]
    mask=abs((t-mid+p/2)%p-p/2)<d/2
    opp=abs((t-mid)%p-p/2)<d/2
    return p,score,d,mid,depth,mask,opp
def average(m):return np.average(y[m],weights=e[m]**-2)
if __name__=='__main__':
    idx=np.arange(len(t))
    grid=np.linspace(1,4,240001)
    for mult in [1,2]:
        g=grid if '--blind' in sys.argv and mult==1 else grid[abs(grid-mult/ref)<=1/np.ptp(t)]
        p,score,d,mid,depth,m,r=box(idx,g)
        print('period (min), box log likelihood, depth (mag)',round(p*1440,5),round(score,2),round(depth,4))
        if mult==1:
            print('visits in box and opposite, weighted means',m.sum(),r.sum(),average(m),average(r))
            print('primary ordinals',idx[m])
            print('opposite ordinals',idx[r])
            print('other visits',average(~(m|r)))
            assert m.sum()==6 and min(y[m])>max(y[~m])
    if '--blind' in sys.argv:
        for j in np.array_split(idx,4):
            a=np.setdiff1d(idx,j)
            p,score,d,mid,depth,m,r=box(a,grid)
            print('omit',j[0],j[-1],round(p*1440,5),round(score,2))

