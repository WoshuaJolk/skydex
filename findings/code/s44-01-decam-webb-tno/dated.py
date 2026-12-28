"""Nominal sky positions for distant objects on first and last reported dates."""
from solar import *
import json
from scipy.optimize import brentq
GM=.000295912208285591
def read(file):
    z=json.loads(file.read_bytes())
    a=pd.DataFrame(z['data'],columns=z['fields'])
    for k in ['epoch','q','e','i','om','w','tp']:a[k]=a[k].astype(float)
    a.epoch-=2400000.5;a.tp-=2400000.5
    return a
def uvw(a):
    ob=np.deg2rad(84381.448/3600)
    c,s=np.cos,np.sin
    R=np.array([[1,0,0],[0,c(ob),s(ob)],[0,-s(ob),c(ob)]])
    i,O,w=np.deg2rad(a[['i','om','w']].to_numpy().T)
    e=np.column_stack([c(O),s(O),0*i]);n=np.column_stack([-s(O)*c(i),c(O)*c(i),s(i)])
    return (e*c(w)[:,None]+n*s(w)[:,None])@R,(-e*s(w)[:,None]+n*c(w)[:,None])@R
def conic(a,t):
    x,y=uvw(a)
    e=a.e.to_numpy();q=a.q.to_numpy();dt=t-a.tp.to_numpy()
    f=np.zeros(len(a))
    for s in [1,-1,0]:
        j=np.flatnonzero(np.sign(1-e)==s)
        if not len(j):continue
        p=e[j];r=q[j];d=dt[j]
        u=np.sqrt(GM*(abs(1-p)/r)**3)*d
        if s==1:
            M=(u+np.pi)%(2*np.pi)-np.pi
            E=np.where(M>=0,np.pi,-np.pi)
            for ii in range(41):
                E-=(E-p*np.sin(E)-M)/(1-p*np.cos(E))
            assert abs(E-p*np.sin(E)-M).max()<2e-11
            f[j]=2*np.arctan(np.sqrt((1+p)/(1-p))*np.tan(E/2))
        elif s==-1:
            H=np.array([brentq(lambda v:y*np.sinh(v)-v-x,-70,70,xtol=2.e-15) for x,y in zip(u,p)])
            f[j]=2*np.arctan(np.sqrt((p+1)/(p-1))*np.tanh(H*.5))
        else:
            g=d*np.sqrt(GM/(2*r**3))
            f[j]=2*np.arctan(2*np.sinh(np.arcsinh(1.5*g)/3.))
    c,s=np.cos(f)[:,None],np.sin(f)[:,None];l=q*(1+e)
    r=l[:,None]/(1+e[:,None]*c)
    return (x*c+y*s)*r,(-x*s+y*(e[:,None]+c))*np.sqrt(GM/l)[:,None]
def run():
    path=Path('.')
    d=read(Path('obs-remote.data'))
    state={'z':pd.read_csv('states.csv').set_index('set').loc['joint'].values,'T':np.asarray(60760.)}
    for lab in ['first_obs','last_obs']:
        a=d[pd.to_datetime(d[lab],errors='coerce').notna()&d[lab].between('1950-03-01','2026-12-27')].copy()
        t=Time(a[lab].to_numpy().astype(str),format='iso',scale='utc').tdb.mjd+.5
        earth=(eph[0,3].compute(t+2400000.5)+eph[3,399].compute(t+2400000.5)).T/au
        model=Motion(state['T'].item(),t,earth,step=4)
        dirs=model.path(state['z'])
        dt=t
        for j in range(4):
            x,_=conic(a,dt)
            v=x+eph[0,10].compute(dt+2400000.5).T/au-earth
            dt=t-norm(v)/173.14463267
        a['miss']=norm(unit(v)-dirs)*sec
        a['au']=norm(v)
        a['rate_allowance']=(.5*.018/np.maximum(norm(v),.001)+.0004)*sec
        a['ratio']=a.miss/a.rate_allowance
        print(lab,len(a),len(d)-len(a),sum(a.miss<900),sum(a.ratio<2),flush=True)
        print(a.nsmallest(3,'miss')[['pdes',lab,'miss','condition_code','au']].to_string(index=False))
        pd.concat([a.nsmallest(10,'miss'),a.nsmallest(10,'ratio')]).drop_duplicates('pdes').to_csv(path/(lab+'.csv'),index=False)

P=Path(".")

from datetime import date
from functools import lru_cache
from scipy.interpolate import CubicSpline
import gzip, hashlib


@lru_cache(None)
def day(y, m):
    return (date(int(y), int(m), 1) - date(1858, 11, 17)).days - 1


def archive(file):
    rows = []
    total = exclude = malformed = valid = 0
    with gzip.open(file, "rb") as raw:
        for total, x in enumerate(raw, 1):
            if not b"1990" <= x[15:19] <= b"2026" or x[14:15] in (
                b"s",
                b"v",
                b"r",
                b"R",
            ):
                exclude += 1
                continue
            try:
                y, m, d = x[15:32].split()
                t = day(y, m) + float(d)
                if x[44:45] not in (b"+", b"-"):
                    raise ValueError("direction")
                ra = 15 * (int(x[32:34]) + int(x[35:37]) / 60 + float(x[38:44]) / 3600)
                de = (int(x[45:47]) + int(x[48:50]) / 60 + float(x[51:56]) / 3600) * (
                    -1 if x[44:45] == b"-" else 1
                )
                if not (0 <= ra < 360 and abs(de) <= 90 and np.isfinite(t)):
                    raise ValueError("invalid degrees")
                rows.append(
                    [total, x[5:12].strip().decode(), x[77:80].decode(), t, ra, de]
                )
                valid += 1
            except (ValueError, UnicodeDecodeError, OverflowError):
                malformed += 1
            if len(rows) >= 50000:
                yield rows
                rows = []
    if rows:
        yield rows
    print("total, excluded, malformed, evaluated", total, exclude, malformed, valid)



def check():
    T=60760.;z={'z':pd.read_csv('states.csv').set_index('set').loc['joint'].values,'C':pd.read_csv('core-cov.csv').values}
    d=np.arange(47888.,61415.)
    t=Time(d,format='mjd',scale='utc').tdb.mjd
    earth=(eph[0,3].compute(t+2400000.5)+eph[3,399].compute(t+2400000.5)).T/au
    m=Motion(T,t,earth,step=5.)
    u=m.path(z['z'])
    v=CubicSpline(d,u)
    C=z['C'];Q=np.linalg.cholesky(C).T
    W=np.stack([(m.path(z['z']+k)-m.path(z['z']-k))*.5 for k in Q],axis=1)
    rms=np.sqrt(np.sum(W*W,axis=(1,2)))*sec
    uncertainty=CubicSpline(d,rms)
    keep=[];cuts=[];N=0
    for block in archive(Path('itf.gz')):
        x=pd.DataFrame(block,columns='line key site mjd ra de'.split())
        N+=len(x)
        ts=x.mjd.values
        a=axes(x.ra.values,x.de.values)[0]
        dist=norm(v(ts)-a)*sec
        er=uncertainty(ts)
        useful=(dist<np.maximum(420.,er*5.+10))
        x['sep']=dist;x['sigma']=er;x['rel']=dist/(er+1.)
        if useful.any():keep.append(x[useful])
        cuts.append(x.nsmallest(4,'sep'))
        if N%2000000==0:print(N,sum(len(y) for y in keep),flush=True)
    a=pd.concat(keep or cuts);pd.concat(cuts).nsmallest(20,'sep').to_csv(P/'itf-nearest.csv',index=False)
    print('counts',N,len(a),sum(a.sep<30),sum(a.rel<5),flush=True)
    print(pd.concat(cuts).nsmallest(7,'sep').round(3).to_string(index=False))
    print(a.nsmallest(7,'rel').round(3).to_string(index=False))

if __name__=='__main__':
    run()
    check()
