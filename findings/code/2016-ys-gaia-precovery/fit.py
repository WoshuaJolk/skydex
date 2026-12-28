"""2016 YS: orbit from the ground positions alone, prediction for Gaia's three crossings of 2016-12-09, then the orbit from everything.
Offline: positions.csv (ground positions and Gaia positions, each with the place of the observer) and bodies.csv (Sun, planets, Moon from JPL's DE440s, every 6 hours).
Run: uv run --with numpy,scipy python fit.py      (about a minute; writes numbers.json)"""
import csv,json,numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
AU=149597870.7; CD=299792.458*86400; AS=206264.80624709636; OBLIQUITY=np.radians(84381.448/3600)
GM=np.array([132712440041.279,22031.868551,324858.592,398600.435507,4902.800118,42828.375816,126712764.1,37940584.8418,5794556.4,6836527.1])*86400.**2   # km3/day2
b=np.array([[float(v) for v in r] for r in list(csv.reader(open('bodies.csv')))[1:]]); BODY=CubicSpline(b[:,0],b[:,1:].reshape(len(b),10,3))
rows=list(csv.DictReader(open('positions.csv'))); n=sum(r['source']=='MPC' for r in rows); m=len(rows)-n
T=np.array([float(r['time_mjd_tdb']) for r in rows]); RA=np.radians([float(r['ra_deg']) for r in rows]); DE=np.radians([float(r['dec_deg']) for r in rows]); OB=np.array([[float(r[f'observer_{a}_km']) for a in 'xyz'] for r in rows])
EAST=np.stack([-np.sin(RA),np.cos(RA),0*RA],1); NORTH=np.stack([-np.sin(DE)*np.cos(RA),-np.sin(DE)*np.sin(RA),np.cos(DE)],1); LOS=np.stack([np.cos(DE)*np.cos(RA),np.cos(DE)*np.sin(RA),np.sin(DE)],1)
EPOCH=57745.0
def path(x):
    def f(t,y): d=BODY(t)-y[:3]; r=np.sqrt((d*d).sum(1)); return np.r_[y[3:],((GM/r**3)[:,None]*d).sum(0)]
    k=dict(method='DOP853',rtol=1e-13,atol=1e-7,dense_output=True); a=solve_ivp(f,(EPOCH,57751.),x,**k).sol; c=solve_ivp(f,(EPOCH,57730.),x,**k).sol
    return lambda t: np.where((t>=EPOCH)[:,None],a(np.maximum(t,EPOCH)).T[:,:3],c(np.minimum(t,EPOCH)).T[:,:3])
def residuals(x):   # observed minus orbit, arcsec east and north; distance in km
    p=path(x); d=p(T)-OB
    for _ in range(2): d=p(T-np.linalg.norm(d,axis=1)/CD)-OB
    r=np.linalg.norm(d,axis=1); u=d/r[:,None]; return -np.c_[(u*EAST).sum(1),(u*NORTH).sum(1)]*AS,r
night=np.array([r['station']+str(int(t+.5)) for r,t in zip(rows[:n],T)]); count=np.array([(night==k).sum() for k in night])
WEIGHTS={'0.5 arcsec, reduced for long runs':.5*np.sqrt(np.maximum(count,4)/4.),'by station':np.array([{'703':1.,'G96':.5}.get(r['station'],.6) for r in rows[:n]])*np.sqrt(np.maximum(count,2)/2.),'0.4 arcsec, all equal':np.full(n,.4)}
def semimajor(x):
    s,v=BODY(EPOCH)[0],BODY(EPOCH,1)[0]; p=x[:3]-s; w=x[3:]-v; h=np.cross(p,w); e=np.cross(w,h)/GM[0]-p/np.linalg.norm(p)
    return np.array([1/(2/np.linalg.norm(p)-w@w/GM[0])/AU,np.linalg.norm(e),np.degrees(np.arccos((h[2]*np.cos(OBLIQUITY)-h[1]*np.sin(OBLIQUITY))/np.linalg.norm(h)))])
STEP=np.r_[[100.]*3,[50.]*3]   # km, km/day
def slopes(x): return np.stack([(residuals(x+STEP*(np.arange(6)==j))[0]-residuals(x-STEP*(np.arange(6)==j))[0]).ravel()/2/STEP[j] for j in range(6)],1)
def fit(x,sigma,gaia):
    h=STEP; use=np.ones(n,bool)
    for it in range(20):
        r,_=residuals(x); J=slopes(x); w=np.repeat(np.r_[np.where(use,1/sigma,0),np.full(m,10. if gaia else 0)],2); A=J*w[:,None]*h; dx=-np.linalg.lstsq(A,r.ravel()*w,rcond=1e-14)[0]*h; x=x+dx; r,dist=residuals(x); new=np.hypot(*r[:n].T)<1.5
        if it>2 and np.linalg.norm(A@(dx/h))<.003 and (new==use).all(): break
        if it>1: use=new
    C=np.linalg.inv(A.T@A)*np.outer(h,h); D=np.stack([(semimajor(x+h*(np.arange(6)==j))-semimajor(x))/h[j] for j in range(6)],1); G=[]
    for i in range(n,n+m):
        c=J[2*i:2*i+2]@C@J[2*i:2*i+2].T; s,V=np.linalg.eigh(c); G.append(dict(total=float(np.hypot(*r[i])),long_axis=float(r[i]@V[:,1]),sigma_long=float(s[1]**.5),short_axis=float(r[i]@V[:,0]),sigma_short=float(s[0]**.5)))
    e=semimajor(x); se=np.sqrt(np.diag(D@C@D.T)); return x,dict(ground_positions_used=int(use.sum()),ground_rms_arcsec=float(np.sqrt((r[:n][use]**2).mean())),a_au=float(e[0]),a_error_au=float(se[0]),e=float(e[1]),e_error=float(se[1]),i_deg=float(e[2]),iterations=it+1,gaia_distance_million_km=[round(float(v)/1e6,3) for v in dist[n:]],gaia_minus_orbit_arcsec=G)
# start: a guessed distance of 1 million km and two sightings a day apart, nothing from any published orbit
i,j=0,int(np.argmin(abs(T[:n]-T[0]-1))); v=BODY(T[0],1)[3]+1e6*(LOS[j]-LOS[i])/(T[j]-T[i]); x=np.r_[OB[i]+1e6*LOS[i]+v*(EPOCH-T[i]),v]
x=least_squares(lambda y:residuals(y)[0][:n].ravel(),x,x_scale=np.r_[[1e4]*3,[1e3]*3],max_nfev=80).x
OUT=dict(ground_positions=n,stations=len({r['station'] for r in rows[:n]}),ground_arc_days=float(np.ptp(T[:n])),first_ground_minus_first_gaia_days=float(T[0]-T[n]),arc_with_gaia_days=float(np.ptp(T)),fits={})
for name,s in WEIGHTS.items():
    x0,a=fit(x,s,False); x1,c=fit(x0,s,True); OUT['fits'][name]={'ground only':a,'ground and Gaia':c}
    print(f"weights: {name}\n   ground only    a = {a['a_au']:.6f} +- {a['a_error_au']:.6f} au, rms {a['ground_rms_arcsec']:.2f} arcsec, {a['ground_positions_used']} of {n} positions; Gaia minus prediction, arcsec: "+'; '.join(f"{g['total']:.2f} (long axis {g['long_axis']:+.2f}, sigma {g['sigma_long']:.1f}; short {g['short_axis']:+.2f}, sigma {g['sigma_short']:.2f})" for g in a['gaia_minus_orbit_arcsec']))
    print(f"   with Gaia      a = {c['a_au']:.6f} +- {c['a_error_au']:.6f} au, e = {c['e']:.6f}, i = {c['i_deg']:.4f} deg, rms {c['ground_rms_arcsec']:.2f} arcsec; error smaller by a factor {a['a_error_au']/c['a_error_au']:.0f}; distance from Gaia {c['gaia_distance_million_km']} million km")
json.dump(OUT,open('numbers.json','w'),indent=1); print(f"ground arc {OUT['ground_arc_days']:.2f} days, with Gaia {OUT['arc_with_gaia_days']:.2f} days; Gaia first saw it {OUT['first_ground_minus_first_gaia_days']:.2f} days before the first ground position")
