"""337-60: does one orbit fit every sighting? Sun and planets pull the asteroid; its place is then worked out as seen from each telescope.
Needs numpy, scipy, pandas, astropy. Usage: python check_orbit.py (beside sightings.csv, orbit.csv and roman-images.csv)"""
import pathlib
import numpy as np,pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.interpolate import CubicSpline
from astropy.time import Time
from astropy.coordinates import get_body_barycentric,EarthLocation
import astropy.units as u
from astropy.utils import iers
iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
H=pathlib.Path(__file__).resolve().parent; GS=0.01720209895**2; C=173.144632674
M=dict(sun=1.,mercury=1/6023600,venus=1/408523.71,earth=1/332946.05,moon=1/27068703.,mars=1/3098708,jupiter=1/1047.3486,saturn=1/3497.898,uranus=1/22902.98,neptune=1/19412.24)
o=pd.read_csv(H/'orbit.csv').set_index('quantity').value; s=pd.read_csv(H/'sightings.csv'); R=pd.read_csv(H/'roman-images.csv')
T=Time(list(s.time_utc.str.rstrip('Z')),scale='utc'); t=T.tdb.mjd; t0=float(o.epoch_mjd_tdb)
g=np.arange(t.min()-30,max(t.max(),t0)+30,1.); G=Time(g,format='mjd',scale='tdb')
P={k:CubicSpline(g,get_body_barycentric(k,G,ephemeris='builtin').xyz.to_value(u.au).T) for k in M}
SITE=dict(G96=(-110.78867,32.44283,2789.),F51=(-156.25589,20.70719,3055.),F52=(-156.25589,20.70719,3055.),X05=(-70.74942,-30.24463,2663.))
earth=get_body_barycentric('earth',T,ephemeris='builtin').xyz.to_value(u.au).T; ob=earth.copy()
rt=Time(list(R.time_utc_middle.str.rstrip('Z')),scale='utc').mjd; sc=R[['spacecraft_x_km','spacecraft_y_km','spacecraft_z_km']].values/1.495978707e8
for i,k in enumerate(s.site_code.astype(str)):
    if k in SITE:
        a,b,h=SITE[k]; ob[i]+=EarthLocation.from_geodetic(a*u.deg,b*u.deg,h*u.m).get_gcrs(T[i]).cartesian.xyz.to_value(u.au)
    else: ob[i]+=[np.interp(T[i].utc.mjd,rt,sc[:,j]) for j in range(3)]
def start(e):
    a,ec,i,n,w,m=e; i,n,w,m=np.radians([i,n,w,m]); E=m
    for _ in range(50): E=m+ec*np.sin(E)
    q=np.array([a*(np.cos(E)-ec),a*np.sqrt(1-ec**2)*np.sin(E),0]); r=a*(1-ec*np.cos(E)); v=np.sqrt(GS*a)/r*np.array([-np.sin(E),np.sqrt(1-ec**2)*np.cos(E),0])
    z=lambda x:np.array([[np.cos(x),-np.sin(x),0],[np.sin(x),np.cos(x),0],[0,0,1]]); X=lambda x:np.array([[1,0,0],[0,np.cos(x),-np.sin(x)],[0,np.sin(x),np.cos(x)]])
    Q=X(np.radians(84381.406/3600))@z(n)@X(i)@z(w); return np.r_[Q@q+P['sun'](t0),Q@v+P['sun'](t0,1)]
def pull(x,y): 
    f=np.zeros(3)
    for k,m in M.items(): d=P[k](x)-y[:3]; f+=GS*m*d/(d@d)**1.5
    return np.r_[y[3:],f]
def off(e):
    y=start(e); back=solve_ivp(pull,(t0,t.min()-1),y,method='DOP853',rtol=1e-11,atol=1e-13,dense_output=True).sol; fwd=solve_ivp(pull,(t0,t.max()+1),y,method='DOP853',rtol=1e-11,atol=1e-13,dense_output=True).sol
    r=[]
    for i,x in enumerate(t):
        lt=0
        for _ in range(4): p=(back if x-lt<t0 else fwd)(x-lt)[:3]-ob[i]; lt=np.sqrt(p@p)/C
        a=np.degrees(np.arctan2(p[1],p[0]))%360; d=np.degrees(np.arcsin(p[2]/np.sqrt(p@p))); r.append([(s.ra_deg[i]-a)*np.cos(np.radians(d))*3600,(s.dec_deg[i]-d)*3600])
    return np.array(r)
e0=np.array([float(o[k]) for k in('semi_major_axis_au','eccentricity','inclination_deg','ascending_node_deg','argument_of_perihelion_deg','mean_anomaly_deg')])
def main():
    a=off(e0); print('as listed: typical offset %.2f, largest %.2f arcsec'%(np.sqrt((a**2).mean()),np.hypot(*a.T).max()))
    st=np.array([1e-7,1e-6,1e-5,1e-4,1e-4,1e-4]); f=least_squares(lambda x:off(e0+x*st).ravel(),np.zeros(6),diff_step=1e-3,x_scale=10.,loss='soft_l1',f_scale=1.); e=e0+f.x*st; b=off(e)
    print('fitted again here:',e.round(7)); print('typical offset %.2f, largest %.2f arcsec, %d positions, %d nights'%(np.sqrt((b**2).mean()),np.hypot(*b.T).max(),len(s),len({(x[:10]) for x in s.time_utc})))
    s['east'],s['north']=b.T; print(s.assign(night=s.time_utc.str[:10]).groupby(['night','site_code'])[['east','north']].mean().round(2).to_string())
if __name__=='__main__': main()
