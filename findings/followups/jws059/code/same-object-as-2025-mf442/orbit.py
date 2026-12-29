"""Reproduce the JWS059 comparison. See README.md for inputs and conventions."""
from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
import csv, json, itertools
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from astropy.time import Time
from astropy.coordinates import EarthLocation
from astropy.utils import iers
from astropy import units as u
from jplephem.spk import SPK

HERE=Path(__file__).resolve().parent
iers.conf.auto_download=False
iers.conf.auto_max_age=None
def rows(file):
    with (HERE/file).open() as f:
        return list(csv.DictReader(f))
def col(tab,k):
    return np.array([float(r[k]) for r in tab])
m,j,alerts=map(rows,['mpc.csv','parent.csv','alerts.csv'])
late=j[12:]
assert len(m)==13 and len(j)==15 and all(r["stn"]=="X05" for r in m)
mt=Time([r["obstime"].rstrip("Z") for r in m],format="isot",scale="utc").mjd
jt=col(j,"mjd_utc")
def points(tab,ra="ra",dec="dec"):
    return np.column_stack([col(tab,ra),col(tab,dec)])
mp=points(m)
jp=points(j,"ra_deg","dec_deg")
def offset(a,b):
    return (a-b)*3600*np.stack([np.cos(np.deg2rad(b[...,1])),np.ones_like(b[...,1])],axis=-1)
norm=lambda x:np.linalg.norm(x,axis=-1)
out={}
matches=[]
for k,r in enumerate(j[:12]):
    h,=np.flatnonzero(abs(mt-jt[k])*86400<.01)
    matches.append(dict(utc=r["utc"],mpc_row=int(h+1),dt_ms=float((jt[k]-mt[h])*86400000),
        separation=float(norm(offset(jp[k],mp[h]))),same_id=bool(m[h]["obssubid"].split("-")[-1]==r["source_id"])))
assert len({x['mpc_row'] for x in matches})==12
out["match"]=matches
groups=[]
for k,r in enumerate(late):
    g=[v for v in alerts if v["visit"]==r["visit"]]
    q,=[v for v in g if v["diaSourceId"]==r["source_id"]]
    assert abs(Time(float(q['midpointMjdTai']),format='mjd',scale='tai').utc.mjd-jt[12+k])*86400<.001
    assert norm(offset(points([q]),jp[12+k]))[0]<.001 and q['band']==r['band']
    groups.append(g)
# N-body propagation of barycentric Cartesian coordinates and their state transition matrix.
path=Path("de440s.bsp")
if not path.exists():
    with urlopen("https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp",timeout=120) as r:
        blob=r.read()
    path.write_bytes(blob)
assert sha256(path.read_bytes()).hexdigest()=="c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2"
eph=SPK.open(str(path))
AU=149597870.7
c=299792.458*86400/AU
epoch=61200.
gm=np.array([132712440041.27942,22031.868551,324858.592,403503.235625,42828.375816,
             126712764.1,37940584.8418,5794556.4,6836527.10058,975.5])*86400**2/AU**3
grid=np.arange(60840.,61244.,.5)
planets=CubicSpline(grid,np.stack([eph[0,a].compute(2400000.5,grid).T/AU for a in [10,*range(1,10)]],axis=1))
eps=np.deg2rad(84381.448/3600)
rot=np.array([[1,0,0],[0,np.cos(eps),-np.sin(eps)],[0,np.sin(eps),np.cos(eps)]])
# MPC get-orb, 2025 MF442, heliocentric ecliptic CAR, MJD 61200 TT.
car=np.array([[19.904715189036,-43.650831479055,-.211497226894197],
              [.00168026923184512,.00148707043720183,.00063064173433672]])
seed=(car@rot.T+np.array(eph[0,10].compute_and_differentiate(2400000.5+epoch))/AU).ravel()
ident=np.eye(3)
def ode(t,y):
    d=planets(t)-y[:3]
    r2=np.einsum('ij,ij->i',d,d)
    w=gm*r2**-1.5
    grad=3*(d.T*(w/r2))@d-w.sum()*ident
    phi=y[6:].reshape(6,6)
    return np.concatenate([y[3:6], w@d, phi[3:].ravel(), (grad@phi[:3]).ravel()])
lon=np.deg2rad(289.25058)
site=EarthLocation.from_geocentric(*(6378.137*np.array([.864981*np.cos(lon),.864981*np.sin(lon),-.500958])),unit=u.km)
clock=Time(np.r_[mt,jt[12:],jt[:12]],format="mjd",scale="utc")
t=clock.tdb.mjd
observer=(eph[0,3].compute(2400000.5,t)+eph[3,399].compute(2400000.5,t)).T/AU+site.get_gcrs(clock).cartesian.xyz.to_value(u.au).T
data=np.vstack([mp,jp[12:],jp[:12]])
def predict(x):
    y=np.r_[x,np.eye(6).ravel()]
    state=np.empty((len(t),42))
    for s in [-1,1]:
        ix=(t-epoch)*s>0
        end=t[ix].min()-1 if s<0 else t[ix].max()+1
        sol=solve_ivp(ode,(epoch,end),y,dense_output=True,method="DOP853",rtol=2e-11,atol=1e-13)
        if not sol.success:raise RuntimeError(sol.message)
        delay=0.
        for _ in range(4):
            state[ix]=sol.sol(t[ix]-delay).T
            delay=norm(state[ix,:3]-observer[ix])/c
    d=state[:,:3]-observer
    vel=state[:,3:6]
    n=d/norm(d)[:,None]
    ra=np.arctan2(n[:,1],n[:,0])
    dec=np.arcsin(n[:,2])
    east=np.array([-np.sin(ra),np.cos(ra),np.zeros_like(ra)]).T
    tangent=np.stack([east,np.cross(n,east)],axis=1)
    phi=state[:,6:].reshape(-1,6,6)[:,:3]
    dt_dx=np.einsum('ij,ijk->ik',n,phi)/(c+(n*vel).sum(1))[:,None]
    jac=tangent@(phi-vel[:,:,None]*dt_dx[:,None,:])*(206264.806247/norm(d))[:,None,None]
    return np.rad2deg(np.column_stack([ra%(2*np.pi),dec])),jac
def elements(x):
    r,v=x.reshape(2,3)@rot
    h=np.cross(r,v)
    a=1/(2/norm(r)-v@v/gm.sum())
    e=norm(np.cross(v,h)/gm.sum()-r/norm(r))
    return np.array([a,e,np.rad2deg(np.arccos(h[2]/norm(h))),a*(1-e)])
def weights(mode):
    cov=np.tile(np.eye(2)*.2**2,(len(t),1,1))
    if mode=="mpc_floor":
        for k,v in enumerate(m):
            a,b,r=[float(v[z]) for z in ["rmsra","rmsdec","rmscorr"]]
            cov[k]=np.array([[a*a,a*b*r],[a*b*r,b*b]])+np.eye(2)*.1**2
    if mode=="night":
        for d in set(mt.astype(int)):
            idx=np.flatnonzero(mt.astype(int)==d)
            cov[idx]*=len(idx)
    return np.linalg.inv(np.linalg.cholesky(cov))
def fit(indices,mode="uniform",obs=data,start=seed):
    ix=np.asarray(indices)
    w=weights(mode)[ix]
    cache=[None,None]
    def evaluate(x):
        if not np.array_equal(cache[0],x):
            p,jac=predict(x)
            cache[:]=[x.copy(),((w@offset(p[ix],obs[ix])[...,None]).ravel(),(w@jac[ix]).reshape(-1,6))]
        return cache[1]
    ls=least_squares(lambda x:evaluate(x)[0],start,jac=lambda x:evaluate(x)[1],method='lm',x_scale='jac',ftol=1e-10,xtol=1e-12,max_nfev=50)
    if not ls.success:raise RuntimeError(ls.message)
    p,jac=predict(ls.x)
    cov=np.linalg.inv(ls.jac.T@ls.jac)
    steps=np.diag(np.sqrt(np.diag(cov))*.001)
    g=np.array([(elements(ls.x+h)-elements(ls.x-h))/(2*h[k]) for k,h in enumerate(steps)])
    skycov=jac@cov@jac.swapaxes(1,2)
    delta=offset(obs,p)
    result=dict(n=len(ix),rms=float(np.sqrt(np.mean(norm(delta[ix])**2))),chi2=float(ls.fun@ls.fun),
        dof=2*len(ix)-6,aeiq=elements(ls.x).tolist(),formal_sigma=np.sqrt(np.diag(g.T@cov@g)).tolist())
    return result,delta,skycov,ls.x
M=list(range(13))
L=[13,14,15]
parent=list(range(16,28))+L
out["mpc_nominal_offsets"]=norm(offset(data,predict(seed)[0]))[:16].tolist()
out['parent_fit']=fit(parent)[0]
out['tests']={}
for mode in ["uniform","mpc_floor","night"]:
    old,d,sky,x=fit(M,mode)
    old["prediction_miss"]=norm(d[L]).tolist()
    old["formal_axes"]=np.sqrt(np.linalg.eigvalsh(sky[L]))[:,::-1].tolist()
    joint,d,_,xf=fit(M+L,mode)
    joint["residuals"]=d[:16].tolist()
    joint["delta_chi2"]=joint["chi2"]-old["chi2"]
    trials=[]
    for size in [1,2]:
        for train in itertools.combinations(L,size):
            test=sorted(set(L)-set(train))
            f,d,sc,_=fit(M+list(train),mode)
            for k in test:
                trials.append(dict(anchors=[late[a-13]['utc'][:10] for a in train],test=late[k-13]['utc'][:10],
                  east=float(d[k,0]),north=float(d[k,1]),miss=float(norm(d[k])),
                  distance_in_error_ellipse=float(np.sqrt(d[k]@np.linalg.solve(sc[k]+np.eye(2)*.04,d[k])))))
    out['tests'][mode]=dict(short=old,joint=joint,held_out=trials)
    if mode=="uniform":
        best=xf
        print("Nominal MPC",out['mpc_nominal_offsets'][-3:],"refit",old["prediction_miss"],flush=True)
    print(mode,joint["aeiq"],joint["formal_sigma"],"held-out max",max(z['miss'] for z in trials),flush=True)
# Repeat the fit with each 2025 UTC night omitted.
out['omit_night']={}
for night in sorted(set(mt.astype(int))):
    f,*_=fit([i for i in M if int(mt[i])!=night]+L)
    out['omit_night'][str(night)]=f["aeiq"]
# Every alert in the three visits gets a turn as sole 2026 anchor.
# Use the 2025 fit to start all runs, without selecting by brightness or reliability.
base=fit(M)[3]
out['local']=[]
for k,g in enumerate(groups):
    for q in g:
        obs=data.copy()
        obs[13+k]=points([q])[0]
        f,delta,_,_=fit(M+[13+k],obs=obs,start=base)
        predicted=obs[L]-delta[L]/3600/np.column_stack([np.cos(np.deg2rad(obs[L,1])),np.ones(3)])
        distances=[float(norm(offset(points(group),predicted[h])).min()) for h,group in enumerate(groups) if h!=k]
        out["local"].append(dict(id=q['diaSourceId'],is_JWS059=q["diaSourceId"]==late[k]["source_id"],
                          nearest=distances,rms=f['rms']))
print("Nearest other anchor",min(min(x["nearest"]) for x in out["local"] if not x["is_JWS059"]))
Path("orbit_results.json").write_text(json.dumps(out,indent=2)+"\n")
