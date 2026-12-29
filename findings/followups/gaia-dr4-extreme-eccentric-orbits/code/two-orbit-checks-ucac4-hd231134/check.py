"""Offline checks for UCAC4 170-189946 and HD 231134. Run with NumPy, pandas and SciPy."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from orbit import cyclefit
from pulse import score,template
import spectra
D=Path(__file__).resolve().parent
def read(name):return pd.read_csv(D/(name+'.csv'))
def output(df,name,write):
    df=df.round(6)
    if write:df.to_csv(D/(name+'.csv'),index=False)
    pd.testing.assert_frame_equal(df,read(name),check_exact=False,atol=1e-6,rtol=0)

def shape(t,P,e,w,t0):
    M=2*np.pi*((t-t0)/P % 1)
    E=np.full_like(M,np.pi)
    for k in range(24):
        E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=np.arctan2(np.sqrt(1-e*e)*np.sin(E),np.cos(E)-e)
    return np.cos(nu+np.deg2rad(w))+e*np.cos(np.deg2rad(w))

def sep(P,e,K,m1):
    f=1.03614e-7*P*K**3*(1-e**2)**1.5
    m2=brentq(lambda m:m**3/(m1+m)**2-f,1e-5,100.)
    rp=215.032*(P/365.25)**(2/3)*(m1+m2)**(1/3)*(1-e)
    return m2,rp

def velocities(write):
    c=read('orbits').iloc[0]
    d=read('rv')
    d['t']=d.obs_time_rv-2739.375
    a=d[d.used]
    b=d[~d.used & d.rv_validity_flag]
    assert len(a)==19 and len(b)==3 and d.transit_id.is_unique
    slow=a[a.radial_velocity<0]
    assert len(slow)==2 and (slow.rv_invalid_reason==512).all() and not slow.rv_validity_flag.any()
    assert (slow.outlier_status==0).all()
    print('Two visits',slow[['transit_id','radial_velocity','radial_velocity_error','rv_outlier_probability']].to_string(index=False))
    print('Other velocities',a[a.radial_velocity>0].radial_velocity.agg(['min','max']).values,'any invalid',(~a.rv_validity_flag).sum())
    print('Interval (days)',np.diff(slow.t)[0])
    print('K/sigma_K',c.semi_amplitude_primary/c.semi_amplitude_primary_error,'NSS flags',int(c['flags']))
    def chisq(tab,pred):return np.sum(((tab.radial_velocity.to_numpy()-pred)/tab.radial_velocity_error.to_numpy())**2)
    def catalog(t):return c.center_of_mass_velocity+c.semi_amplitude_primary*shape(t,c.period,c.eccentricity,c.arg_periastron,c.t_periastron)
    original=chisq(a,catalog(a.t.values))
    assert abs(original-c.obj_func_value)<.001
    print('Fixed catalog chi-square',original)
    x=a[a.rv_validity_flag]
    mean=np.average(x.radial_velocity,weights=x.radial_velocity_error**-2)
    print('13 valid, fitted visits: chi-square catalog and constant',chisq(x,catalog(x.t.values)),chisq(x,mean))
    print('Constant from 13 valid fitted visits',mean,'external score',chisq(b,mean))
    chart=pd.DataFrame(dict(visit=[1,2,3],days=b.t.values,observed=b.radial_velocity.values,err=b.radial_velocity_error.values))
    m=read('stellar').iloc[0]
    print('FLAME mass and radius',m.mass_flame,m.radius_flame)
    rows=[]
    for n in [32,36,152]:
        chi,P,e,K,g,w,t0=cyclefit(a.t.values,a.radial_velocity.values,a.radial_velocity_error.values,n)
        pred=g+K*shape(b.t.values,P,e,w,t0)
        score_b=chisq(b,pred)
        valid22=d[d.used|d.rv_validity_flag]
        refit=cyclefit(valid22.t.values,valid22.radial_velocity.values,valid22.radial_velocity_error.values,n)
        m2,rp=sep(P,e,K,m.mass_flame)
        print(n,'per-visit contributions',np.round(((b.radial_velocity.values-pred)/b.radial_velocity_error.values)**2,3))
        rows.append([n,P,e,K,g,w,t0,chi,score_b,refit[0],m2,rp])
        chart['fit'+str(n)]=pred
    chart['constant']=mean
    fits=pd.DataFrame(rows,columns='cycles period ecc K gamma omega t0 chi19 chi3 refit_chi22 m2_min rp_edge_on'.split())
    print(fits.round(5).to_string(index=False))
    print(chart.round(3).to_string(index=False))
    output(chart,'chart',write)
    output(fits,'fits',write)
    light=read("light")
    rel=light.g_flux/np.median(light.g_flux)-1
    print('G count, MAD-based scatter and offsets (%)',len(light),148.26*np.median(abs(rel)),100*rel[light.transit_id.isin(spectra.spikes)].values)
    third=d[d.transit_id==spectra.spikes[-1]].iloc[0]
    print('Next visit, hours and predicted RV',(third.t-slow.t.iloc[1])*24,catalog(np.array([third.t])))
    hd=read('hd')
    h=read('orbits').iloc[1]
    assert hd.rv_validity_flag.all()
    col=shape(hd.obs_time_rv.values-2739.375,h.period,h.eccentricity,h.arg_periastron,h.t_periastron)
    X=np.column_stack([np.ones(len(hd)),col])/hd.radial_velocity_error.values[:,None]
    b=np.linalg.lstsq(X,hd.radial_velocity.values/hd.radial_velocity_error.values,rcond=None)[0]
    reference=2*np.pi*149597870.7*h.semi_major_axis/h.parallax*np.sin(np.deg2rad(h.inclination))/(h.period*86400*np.sqrt(1-h.eccentricity**2))
    print('HD 231134: N, K, conditional SE, photocenter K scale, Gaia LIA K',len(hd),b[1],np.sqrt(np.linalg.inv(X.T@X)[1,1]),reference,read('orbits').iloc[2].semi_amplitude_primary)
    print('HD fit chi-square and constant',chisq(hd,b[0]+b[1]*col),chisq(hd,np.average(hd.radial_velocity,weights=hd.radial_velocity_error**-2)))

def photometry():
    p=read('orbits').iloc[0]
    curves=read('samples')
    regressors=read('nuisance').values
    tests=read('tests').set_index('sector')
    geo=read('geometry')
    assert len(regressors)==len(curves)==8393
    for s,c in curves.groupby('sector'):
        t=c.t.values
        y=c.flux.values
        seg=np.cumsum(np.r_[False,np.diff(t)>.4])
        cols=[]
        for j in np.unique(seg):
            k=seg==j
            cols.extend([k.astype(float),k*(t-t[k].mean())])
        q=np.linalg.qr(np.column_stack(cols+[regressors[c.index]]))[0]
        assert np.max(abs(y-q@(q.T@y)-c.resid.values))<1e-5
        good,v,calc=score(t,y,q,p.period)
        assert good.all()
        test=np.arange(0,192,8)
        pulse=np.mean([template(t+dt,p.period,(test+.5)*p.period/192) for dt in np.arange(-4,5)/(48*9)],axis=0)
        data=[]
        for gain in geo.loc[geo.sector==s,'gain']:
            r=calc(y[:,None]+.02*gain*pulse)
            j=np.arange(len(test))
            data.extend(np.maximum(r[test,j],r[test+1,j]))
        check=[len(t),np.max(abs(v)),min(data),np.median(data),max(data)]
        assert np.allclose(check,tests.loc[s,['n','max_abs','inj_low','inj_mid','inj_high']].values,atol=2e-6)
        print('TESS',s,'count',len(t),'max and injection range (%)',np.round(100*np.array(check[1:]),4))
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    velocities(parser.parse_args().write)
    photometry()
    spectra.main()
    print('Verified the orbit comparisons, chart and seven TESS tests.')
