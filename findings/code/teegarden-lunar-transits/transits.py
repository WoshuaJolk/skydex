"""Where does the Moon cross the Sun while Earth misses it? Gaia DR4 / DE440s.
Times are seconds from J2000 TDB. Distances in km. Observer at star's propagated
catalogue position. Straight-ray Solar System geometry, no detectability claim.
"""
from pathlib import Path
from functools import lru_cache
import hashlib, urllib.request
import numpy as np
import pandas as pd
from scipy.interpolate import CubicHermiteSpline
from jplephem.spk import SPK

ROOT = Path(__file__).resolve().parent
INP, OUT = ROOT/'data', ROOT/'results'
C, DAY = 299792.458, 86400.
YEAR = 365.25 * DAY
MAS = np.deg2rad(1/3600000)
AU = 149597870.700
RS, RE, RM = 695700., 6378.1, 1737.4
SAMPLE_HASH = '07fab84586d1d2c6b9be62edb4ef9f1e206a445c9887c0ca66d182588950e56f'
INPUTS = {
    'sample.csv': ('https://seticommons.org/files/'+SAMPLE_HASH+'/sample.csv', SAMPLE_HASH),
    'de440s.bsp': ('https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp',
                   'c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2')}
def get_inputs():
    for name,(url,h) in INPUTS.items():
        f=INP/name
        if not f.exists():
            INP.mkdir(exist_ok=True)
            urllib.request.urlretrieve(url,f)
        if hashlib.sha256(f.read_bytes()).hexdigest()!=h:
            raise ValueError('Unexpected input checksum for '+name)
    df=pd.read_csv(INP/'sample.csv', dtype={'source_id':'str'})
    assert df.source_id.is_unique and len(df)==6760
    return df

def dot(x,y): return np.sum(x*y,axis=-1)
def norm(x): return np.sqrt(dot(x,x))
def scale(x,u): return np.asarray(x)[...,None]*u

def observer(df):
    a,d=np.deg2rad(df.ra.to_numpy()),np.deg2rad(df.dec.to_numpy())
    ca,sa,cd,sd=np.cos(a),np.sin(a),np.cos(d),np.sin(d)
    u=np.stack((ca*cd,sa*cd,sd),axis=-1)
    p=np.stack((-sa,ca,0.*ca),axis=-1)
    q=np.stack((-ca*sd,-sa*sd,cd),axis=-1)
    distance=AU/(MAS*df.parallax.to_numpy())
    vr=df.rv.to_numpy()
    omega=scale(df.pmra.to_numpy(),p)+scale(df.pmdec.to_numpy(),q)
    vel=scale(vr,u)+scale(distance*MAS/YEAR*(1.+vr/C),omega)
    # Catalogue epoch is SSB reception, not epoch of stellar emission.
    origin=scale(distance,u)-scale((df.ref_epoch.to_numpy()-2000)*YEAR-distance/C,vel)
    return origin,vel

@lru_cache(None)
def interpolants(begin=1999,end=2051,step=.25):
    # 6h sampling of DE440s states with cubic Hermite (use ephemeris velocities).
    times=np.arange((begin-2000)*365.25,(end-2000)*365.25+step,step)
    with SPK.open(str(INP/'de440s.bsp')) as kernel:
        def ephem(i,j):
            pos,vel=kernel[i,j].compute_and_differentiate(2451545.,times)
            return np.stack((pos.T, vel.T/DAY))
        emb=ephem(0,3)
        states=[ephem(0,10),emb+ephem(3,399),emb+ephem(3,301)]
    return [CubicHermiteSpline(times*DAY,y,v,extrapolate=False) for y,v in states]

def geometry(t,r,v,body,ep=None):
    """Limb clearance uses a common reception time for the body and Sun.
    Impact = sky-plane radius of body centre in km at the body distance.
    """
    if ep is None: ep=interpolants()
    body_state=ep[body]
    x=body_state(t)
    speed=body_state(t,1)
    # Future stellar reception time, solved separately for each occulting body.
    arrival=t+norm(r-x)/C
    for _ in range(4): arrival=t+norm(r+scale(arrival,v)-x)/C
    obs=r+scale(arrival,v)
    ray=obs-x
    D=norm(ray)
    k=scale(1/D,ray)
    # (Dsun-D)/c using the difference of squares to retain precision.
    emit=t-AU/C
    for _ in range(3):
        z=x-ep[0](emit)
        Dsun=norm(ray+z)
        emit=t-(2*dot(ray,z)+dot(z,z))/((Dsun+D)*C)
    impact=scale(D/Dsun,z-scale(dot(z,k),k))
    # Approximate time derivative for iteration. A small error in this vector
    # has only second-order effect on the minimized sky-plane separation.
    rel=speed-ep[0](emit,1)
    kdot=scale(1/D,v-speed-scale(dot(v-speed,k),k))
    dv=rel-scale(dot(rel,k),k)-scale(dot(z,k),kdot)
    return impact,dv,RS*D/Dsun,arrival,emit

def solve(t,r,v,body,ep=None):
    for j in range(7):
        b,d,_,_,_=geometry(t,r,v,body,ep)
        shift=dot(b,d)/dot(d,d)
        t=t-shift
        if np.max(np.abs(shift))<1.e-4: break
    b,d,s,a,e=geometry(t,r,v,body,ep)
    residual=np.abs(dot(b,d)/dot(d,d))
    if not np.all(residual<.005): raise ArithmeticError(str(np.max(residual)))
    if not np.all((t-e>470)&(t-e<530)): raise ArithmeticError('Opposition branch')
    return t,norm(b),s,a

def initial(year,lon):
    # Use a year label for a season anchored to the same ecliptic longitude.
    return ((np.asarray(year)-2000.)*365.25636+((lon-100.38)%360)/360*365.25636)*DAY

def pairs(df,year,ep=None):
    r,v=observer(df)
    # Compute longitude from RA and Dec for all sources, including NSS rows.
    a,d=np.deg2rad(df.ra.to_numpy()),np.deg2rad(df.dec.to_numpy())
    eps=np.deg2rad(23.43929111)
    lon=np.rad2deg(np.arctan2(np.cos(eps)*np.sin(a)+np.sin(eps)*np.tan(d),np.cos(a)))
    start=initial(year,lon)
    te,be,se,ae=solve(start,r,v,1,ep)
    tm,bm,sm,am=solve(te,r,v,2,ep)
    assert np.max(np.abs(tm-te))<5*3600
    return pd.DataFrame(dict(source_id=df.source_id.to_numpy(),season=year,
        earth_t=te,moon_t=tm,earth_miss=be-se-RE,moon_inside=sm-RM-bm,
        moon_b=bm,earth_b=be,received_jyear=2000+am/YEAR))

def run():
    df=get_inputs()
    OUT.mkdir(exist_ok=True)
    chunks=[]
    for y in range(2000,2050):
        chunks.append(pairs(df,y))
    allp=pd.concat(chunks,ignore_index=True)
    for margin in [0,1000,3000,5000]:
        good=allp[(allp.earth_miss>margin)&(allp.moon_inside>margin)]
        safe=allp.groupby('source_id').earth_miss.min()>margin
        print('margin',margin,'events',len(good),'directions',good.source_id.nunique(),
            'multiple',sum(good.source_id.value_counts()>1),
            'always Earth out',sum(safe.loc[good.source_id.unique()]))
    allp.to_csv(OUT/'pairs.csv.gz',index=False,float_format='%.8f')
    g=allp[(allp.earth_miss>1000)&(allp.moon_inside>1000)]
    out=df.set_index('source_id')[['parallax','ruwe','astro_src','rv_src','host','kf_name']].copy()
    out['distance_pc']=1000/out.parallax
    out['earth_min']=allp.groupby('source_id').earth_miss.min()
    out['n']=g.source_id.value_counts()
    out['first']=g.groupby('source_id').season.min()
    out['last']=g.groupby('source_id').season.max()
    out=out[out.n.notna()].sort_values('distance_pc')
    out.to_csv(OUT/'directions.csv')
    g.to_csv(OUT/'events.csv',index=False,float_format='%.6f')
    print(out.head(10).round(2).to_string())
    print('named planet hosts',out.host.dropna().to_dict())
if __name__=='__main__': run()
