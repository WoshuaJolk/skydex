"""Speed, escape speed, closest approach to the Galactic centre and arrival direction of J1621 for each distance (transit-bootstrap motion errors)."""
import numpy as np, astropy.units as u
from astropy.coordinates import SkyCoord, Galactocentric, galactocentric_frame_defaults
galactocentric_frame_defaults.set('v4.0'); rng=np.random.default_rng(3); N=4000
S=np.array([[.114**2,.54*.114*.171],[.54*.114*.171,.171**2]])*1.04**2
pm=rng.multivariate_normal([-.510,-.770],S,N); rv=rng.normal(1600,15,N)
def vc2phi(r):  # MW: NFW 1.0e12 (c=12)+6e10 disc as point beyond 20 kpc; flat-ish inside
    G=4.30091e-6; M=1.0e12; rv_=206.; c=12.; rs=rv_/c; m=np.log(1+c)-c/(1+c); return np.sqrt(2*(G*M/m*np.log(1+r/rs)/r+G*6e10/np.hypot(r,3.)))
print('D kpc | r | V_gal | v_rad v_tan | escape | V/esc | closest pass kpc 50% [2.5,97.5] | P(<1),P(<5) | pass time Myr | origin direction l b (68% radius)')
def run(D,pm,rv):
    c=SkyCoord(ra=245.28999663*u.deg,dec=39.77571934*u.deg,distance=D*u.kpc*np.ones(len(rv)),pm_ra_cosdec=pm[:,0]*u.mas/u.yr,pm_dec=pm[:,1]*u.mas/u.yr,radial_velocity=rv*u.km/u.s,frame='icrs').transform_to(Galactocentric())
    return c.cartesian.xyz.to_value(u.kpc).T, c.velocity.d_xyz.to_value(u.km/u.s).T
for D in (0.5,2,10,20,30,40,50,60,70,80,96,120,150,200,250,300,350,400,450):
    X,V=run(D,pm,rv); r=np.linalg.norm(X,axis=1); s=np.linalg.norm(V,axis=1); n=V/s[:,None]; vr=(X*V).sum(1)/r; vt=np.sqrt(np.maximum(s**2-vr**2,0)); back=(X*n).sum(1); b=np.linalg.norm(X-back[:,None]*n,axis=1); b=np.where(back>0,b,r)
    m=-n.mean(0); m/=np.linalg.norm(m); sep=np.degrees(np.arccos(np.clip((-n)@m,-1,1))); lo_,la_=np.degrees(np.arctan2(m[1],m[0]))%360,np.degrees(np.arcsin(m[2]))
    e=vc2phi(r.mean()); print('%5.1f | %5.0f | %5.0f+-%3.0f | %5.0f %5.0f | %4.0f | %.1f | %5.1f [%5.1f,%5.1f] | %.3f %.3f | %4.0f | %3.0f %+3.0f (%.0f)'%(D,r.mean(),s.mean(),s.std(),vr.mean(),vt.mean(),e,s.mean()/e,*np.percentile(b,(50,2.5,97.5)),(b<1).mean(),(b<5).mean(),np.median(back/s)*977.8,lo_,la_,np.percentile(sep,68)))
print('motion expected for a straight path from the centre, and chi2 against the measured motion'); iS=np.linalg.inv(S); best=[]
for D in np.r_[5:200:5.,200:451:50.]:
    X0=run(D,np.zeros((1,2)),np.array([1600.]))[0][0]; gal=X0/np.linalg.norm(X0); cs=SkyCoord(x=X0[0]*u.kpc,y=X0[1]*u.kpc,z=X0[2]*u.kpc,frame=Galactocentric())
    lo=1500.
    for _ in range(30):
        c=SkyCoord(x=X0[0]*u.kpc,y=X0[1]*u.kpc,z=X0[2]*u.kpc,v_x=gal[0]*lo*u.km/u.s,v_y=gal[1]*lo*u.km/u.s,v_z=gal[2]*lo*u.km/u.s,frame=Galactocentric()).icrs; lo+=1600-c.radial_velocity.to_value(u.km/u.s)
    p=np.array([c.pm_ra_cosdec.value,c.pm_dec.value]); d=p-[-.510,-.770]; best.append((d@iS@d,D,*p))
for q in best:
    if q[1] in(10,20,30,50,60,70,80,90,100,120,150,200,300,400): print('D %3.0f expected pm %+.2f %+.2f chi2 %.0f'%(q[1],q[2],q[3],q[0]))
print('best',min(best))
