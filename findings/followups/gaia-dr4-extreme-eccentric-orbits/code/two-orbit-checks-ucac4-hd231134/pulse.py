"""Test repeated two-hour pulses, independent of the predicted absolute phase."""
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.ndimage import map_coordinates


D=Path(__file__).resolve().parent
def phase(t,period,ref):
    return ((t-ref)/period+.5)%1-.5

def template(t,period,epochs,width=2):
    return np.exp(-4*np.log(2)*(phase(t[:,None],period,epochs)*period*24/width)**2)

def score(t,y,Q,P,width=2):
    epochs=np.arange(192)*P/192
    f=template(t,P,epochs,width)
    # Score only well-sampled phases. No residual cuts on target flux.
    k=(f>.5).sum(0)>=8
    x=f-Q@(Q.T@f)
    raw=(x.T@y)/(x*x).sum(0)
    def amps(yy):
        return (x.T@yy)/np.sum(x*x,axis=0)[:,None]
    return k,raw,amps

def work():
    from tess import sectors
    out=[]
    curves=[]
    geometry=[]
    p=pd.read_csv('orbits.csv').iloc[0]
    for s in sectors:
        z=np.load(f'fit{s}.npz')
        t=z['time'];y=z['flux'];Q=z['projection']
        k,a,amps=score(t,y,Q,p.period)
        assert k.all()
        # Inject a 2% signal into the pixel model, varying the true center by 0.10 pixel.
        # The temporal filter and extraction matrix are held fixed. Applying the target
        # weights to each injected image and then adding is exact for this linear map.
        test=np.arange(0,192,8)
        # Halfway between search points, averaged over each 30-minute sample.
        pulse=np.mean([template(t+dt,p.period,(test+.5)*p.period/192) for dt in np.arange(-4,5)/(48*9)],axis=0)
        ii=np.arange(len(test))
        rec=[]
        for dx,dy in ((0,0),(.1,0),(-.1,0),(0,.1),(0,-.1)):
            x,y0=z['xy']+[dx,dy]
            m=map_coordinates(z['prf'],[58+9*(z['Y']-y0),58+9*(z['X']-x)],order=1)
            gain=z['W'][0]@m
            geometry.append(dict(sector=s,dx=dx,dy=dy,gain=gain,base=float(z['base']),xshift=z['shift'][0],yshift=z['shift'][1]))
            yadd=.02*gain*pulse
            result=amps(y[:,None]+yadd)
            rec.extend(np.maximum(result[test,ii],result[test+1,ii]))
        m=np.median(z['resid'])
        row=dict(sector=s,n=len(t),scatter=1.4826*np.median(abs(z['resid']-m)),
                 max_abs=np.max(abs(a)),inj_low=min(rec),inj_mid=np.median(rec),inj_high=max(rec))
        for w in (1,4):
            aa=score(t,y,Q,p.period,w)
            row['max_abs_'+str(w)+'h']=np.max(abs(aa[1][aa[0]]))
        # Sweep the period around the catalog solution (three quoted standard errors).
        row['range_max']=max(abs(score(t,y,Q,pp)[1]).max() for pp in np.linspace(p.period-3*p.period_error,p.period+3*p.period_error,13))
        row['alternate_max']=max(abs(score(t,y,Q,3.50223)[1]))
        out.append(row)
        # Keep detrended flux for an offline pulse search, in addition to raw per-bin fits.
        curves.append(pd.DataFrame(dict(sector=s,t=t,flux=y,resid=z['resid'])))
    pd.DataFrame(geometry).to_csv("geometry.csv",index=False,float_format='%.9f')
    pd.concat(curves).to_csv('samples.csv',float_format='%.8f',index=False)
    pd.DataFrame(out).to_csv('tests.csv',index=False,float_format='%.8f')
    print(pd.DataFrame(out).round(5).to_string(index=False))
if __name__=='__main__':work()
