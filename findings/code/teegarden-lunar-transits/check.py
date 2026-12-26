"""Astrometric scatter, observer offsets and convergence for transits.py."""
from transits import (get_inputs,pairs,INP,OUT,observer,solve,geometry,interpolants,DAY,
                      YEAR,MAS,AU,RE,RS,RM,C,norm,dot,scale)
import numpy as np
import pandas as pd
from pathlib import Path
from jplephem.spk import SPK

TG='35226776302030976'
dims=['ra','dec','parallax','pmra','pmdec']
def draws(df,n,seed):
    """Draw one block per star. Correlations refer to RA* and Dec on the tangent plane."""
    rng=np.random.default_rng(seed)
    corr=np.tile(np.eye(5),(len(df),1,1))
    for i,u in enumerate(dims):
        for j,w in enumerate(dims):
            if i<j: corr[:,i,j]=corr[:,j,i]=df[u+'_'+w+'_corr']
    assert np.isfinite(corr).all()
    err=df[[p+'_error' for p in dims]].to_numpy(dtype=float)
    cov=corr*err[:,:,None]*err[:,None,:]
    delta=rng.standard_normal((len(df),n,5))@np.linalg.cholesky(cov).transpose(0,2,1)
    x=df.iloc[np.repeat(np.arange(len(df)),n)].reset_index(drop=True).copy()
    delta=delta.reshape((-1,5))
    delta[:,0]/=3600000*np.cos(np.deg2rad(x.dec.to_numpy()))
    delta[:,1]/=3600000
    x[dims]=x[dims].to_numpy()+delta
    x['rv']=x.rv+rng.standard_normal(len(x))*x.erv
    assert np.all(x.parallax>0)
    return x

def assess_tg(df,n=10000):
    x=draws(df[df.source_id==TG],n,352267)
    nominal=df.loc[df.source_id==TG]
    rows=[]
    for season in (2006,2011,2013,2014,2015,2016,2017,2018,2019):
        y=pairs(x,season)
        mid=pairs(nominal,season).iloc[0]
        arrival=(y.received_jyear-mid.received_jyear)*YEAR/3600
        e=y.earth_miss.to_numpy()
        m=y.moon_inside.to_numpy()
        rows.append(dict(season=season,draws=n,
            sigma_e_km=e.std(),sigma_m_km=m.std(),sigma_arrival_h=arrival.std(),
            earth_min_km=e.min(),earth_max_km=e.max(),moon_min_km=m.min(),moon_max_km=m.max(),
            earth_any=(e<0).sum(),earth_full=(e<-2*RE).sum(),
            moon_any=(m>-2*RM).sum(),moon_full=(m>0).sum()))
    pd.DataFrame(rows).to_csv(OUT/'teegarden_mc.csv',index=False,float_format='%.6f')
    print(pd.DataFrame(rows).round(3).to_string(index=False))

def assess_all(df,n=256):
    """Check both signs of every nominal 1000 km margin event. Do not reselect."""
    g=pd.read_csv(OUT/'events.csv',dtype={'source_id':str})
    sample=df.set_index('source_id').loc[g.source_id.unique()].reset_index()
    x=draws(sample,n,25062026)
    x.index=pd.MultiIndex.from_arrays([x.source_id,np.tile(np.arange(n),len(sample))])
    lookup={s:i for i,s in enumerate(sample.source_id)}
    event_index=n*np.array([lookup[s] for s in g.source_id])[:,None]+np.arange(n)
    rows=[]
    for start in range(0,len(g),32):
        end=min(start+32,len(g))
        ix=event_index[start:end].ravel()
        a=g.iloc[start:end].copy()
        y=pairs(x.iloc[ix].reset_index(drop=True),np.repeat(a.season.to_numpy(),n))
        e=y.earth_miss.to_numpy().reshape(-1,n)
        m=y.moon_inside.to_numpy().reshape(-1,n)
        a['n']=n
        a['keep_contact_geometry']=((m>0)&(e>0)).sum(axis=1)
        a['keep_1000km']=((m>1000)&(e>1000)).sum(axis=1)
        a['e_sd']=e.std(axis=1)
        a['m_sd']=m.std(axis=1)
        rows.append(a)
    events=pd.concat(rows,ignore_index=True)
    print('any change in physical signs',sum(events.keep_contact_geometry<n))
    print('any change in 1000 km selection',sum(events.keep_1000km<n))
    print('largest e,m sigmas km',events.e_sd.max(),events.m_sd.max())
    events.to_csv(OUT/'tested_events.csv',index=False,float_format='%.6f')

def sensitivities(df):
    star=df[df.source_id==TG]
    o,v=observer(star)
    rows=[]
    # Perturb the fixed observer line by up to 1 au across the sky.
    # Test trajectory assumptions, not a distribution of planet orbits.
    a,d=np.deg2rad(star[['ra','dec']].to_numpy()[0])
    east=np.array([-np.sin(a),np.cos(a),0.])
    north=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)])
    for season in (2006,2011,2013,2014,2019):
        base=pairs(star,season).iloc[0]
        for i,j in [(0,0)]+[(np.sin(t),np.cos(t)) for t in np.arange(16)*np.pi/8]:
            r=o+AU*(i*east+j*north)
            _,b,s,_=solve(np.array([base.earth_t]),r,v,1)
            _,m,w,_=solve(np.array([base.moon_t]),r,v,2)
            rows.append([season,i,j,(b-s-RE)[0],(w-RM-m)[0]])
    tab=pd.DataFrame(rows,columns=['season','east_au','north_au','earth_miss','moon_inside'])
    tab.to_csv(OUT/'offsets.csv',index=False,float_format='%.6f')
    print(tab.groupby('season')[['earth_miss','moon_inside']].agg(['min','max']).round(3))
    print('Parallax zero-point stress, mas')
    for dp in [-.05,0,.05]:
        x=star.copy()
        x['parallax']=x.parallax+dp
        print(dp,pairs(x,2013)[['received_jyear','earth_miss','moon_inside']].values)

def control():
    rng=np.random.default_rng(111)
    t=rng.uniform(0,50*YEAR,20000)
    spl=interpolants()
    with SPK.open(str(INP/'de440s.bsp')) as kernel:
        ref=lambda a,b:kernel[a,b].compute(2451545.,t/DAY).T
        for s,x in zip(spl,[ref(0,10),ref(0,3)+ref(3,399),ref(0,3)+ref(3,301)]):
            print('Max interpolation error (km)',norm(s(t)-x).max())
    # Exact central Earth and lunar alignments for a fictitious static observer.
    for j in (1,2):
        t=np.array([1.,1.e8,4.e8,9.e8])
        x=spl[j](t)
        emit=t
        for _ in range(4):
            z=x-spl[0](emit)
            emit=t-norm(z)/C
        r=x+scale(AU/(10*MAS*norm(z)),z)
        v=np.zeros_like(x)
        ts,bs,_,_=solve(t+5.*3600,r,v,j)
        assert max(abs(ts-t))<.001 and max(bs)<.01
        print('Central transit check, max km:',bs.max())

if __name__=='__main__':
    df=get_inputs()
    control()
    assess_tg(df)
    sensitivities(df)
    assess_all(df)
