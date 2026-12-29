"""Measure broad calcium features in the released Gaia epoch spectra.
The scan is a diagnostic. It does not reproduce the Gaia RVS pipeline.
"""
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from pathlib import Path
D=Path(__file__).resolve().parent
spikes=[38699403296822479,45668926077032000,45673018353697069]
def load():
    f,e=(pd.read_csv(D/(k+".csv"),index_col=0) for k in ('flux','flux_error'))
    assert f.columns.equals(e.columns) and f.index.equals(e.index)
    return f.index.to_numpy(),f.T.values,e.T.values,np.array(f.columns,dtype='int64')
def profile(x,v,depth,width):
    centers=np.array([850.035,854.444,866.452])*(1+v/299792.458)
    return -np.sum(depth/(1+((x[:,None]-centers)/width)**2),axis=1)
def fit(x,f,e):
    k=(x>846.5)&(x<869.5)&np.isfinite(f)&np.isfinite(e)&(e>0)
    y=f[k];w=e[k];xx=x[k]
    def res(p):
        return (y-p[0]-p[1]*(xx-858)-profile(xx,p[2],p[3:6],p[6]))/w
    return least_squares(res,[1.,0.,160,.28,.50,.48,.15],bounds=([.3,-.1,50,0,0,0,.025],[1.7,.1,250,1,1,1,.4])).x
def scan(x,y,err,p,v,subset=None):
    ok=(x>846.5)&(x<869.5)&np.isfinite(y)&np.isfinite(err)&(err>0)
    if subset is not None:ok &= subset
    xx=x[ok]; w=err[ok]; z=y[ok]/w
    # Remove a free continuum slope and intercept from both data and trial template.
    q=np.linalg.qr(np.column_stack([np.ones(len(xx)),xx-858])/w[:,None])[0]
    z-=q@(q.T@z)
    b=np.array([profile(xx,r,p[3:6],p[6]) for r in v])/w
    b-=(b@q)@q.T
    n=np.linalg.norm(b,axis=1)
    return b/n[:,None],z,n
def main():
    x,F,E,ids=load()
    rv=pd.read_csv(D/'rv.csv').set_index('transit_id').loc[ids]
    k=(rv.rv_validity_flag & rv.used).to_numpy()
    w=np.where(np.isfinite(F[k])&np.isfinite(E[k])&(E[k]>0),1/E[k]**2,0)
    good=w.sum(axis=0)>0
    p=fit(x[good],(np.nan_to_num(F[k])*w).sum(axis=0)[good]/w.sum(axis=0)[good],w.sum(axis=0)[good]**-.5)
    print('Template from',k.sum(),'valid fitted epochs',p.round(4))
    v=np.arange(-1200,1201,5)
    rng=np.random.default_rng(20261229)
    visits=spikes+[65844199141069169]
    for tid,pred in zip(visits,[-187.333,-108.737,-147.79,163.626]):
        j=np.where(ids==tid)[0][0]
        t=np.r_[v,pred,p[2]]
        b,y,n=scan(x,F[j],E[j],p,t)
        score=b@y
        i=score[:-2].argmax()
        alt=np.where(np.abs(v-v[i])>70,score[:-2],-np.inf).argmax()
        print(tid,'best and rival',v[i],round(score[i],2),v[alt],round(score[alt],2),'predicted and ordinary',score[-2:].round(2))
        # Compare templates with depths fixed at the same strength as the valid stack.
        delta=2*(n*score)-n**2
        print('fixed depth, chi2(ordinary) minus chi2(orbit)',round(delta[-2]-delta[-1],2))
        if tid==visits[-1]:
            trial=np.array([120.695,163.626])
            print('scores at alternate and catalog predictions',np.round(scan(x,F[j],E[j],p,trial)[0]@y,3))
        # Recovery exercise conditional on the empirical spectrum shape.
        # Draw independent noise at the quoted per-pixel uncertainties and
        # unit-variance noise with nearest-neighbor covariance 0.40.
        if tid in visits[:2] or tid==visits[-1]:
            for corr in (False,True):
                noise=rng.normal(size=(len(y)+1,500))
                z=(noise[:-1]+.5*noise[1:])/np.sqrt(1.25) if corr else noise[:-1]
                peaks=b[:-2]@(z+(n[-2]*b[-2])[:,None])
                got=v[np.argmax(peaks,axis=0)]
                print('neighbor correlation',.4 if corr else 0,'injected RV',pred,
                      'within 40 km/s out of 500',int(np.sum(abs(got-pred)<=40)))
        for m in range(3):
            q=p.copy();q[3:6]=0;q[3+m]=p[3+m]
            h=scan(x,F[j],E[j],q,t[-2:])[0]@y
            print(m,h.round(2),end=' ')
        print()
if __name__=='__main__':main()
