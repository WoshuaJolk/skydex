import numpy as np,pandas as pd
from astropy.time import Time
from astropy.coordinates import EarthLocation,get_body_barycentric_posvel,solar_system_ephemeris
import astropy.units as u
GM=0.01720209895**2; EPS=np.radians(23.43929111)
def obs(t_tai):
    T=Time(t_tai,format='mjd',scale='tai')
    loc=EarthLocation.from_geodetic(-70.7494*u.deg,-30.2446*u.deg,2663*u.m)
    e,_=get_body_barycentric_posvel('earth',T); s,_=get_body_barycentric_posvel('sun',T)
    g=loc.get_gcrs_posvel(T)[0]
    return np.array([(e.x-s.x+g.x).to_value(u.au),(e.y-s.y+g.y).to_value(u.au),(e.z-s.z+g.z).to_value(u.au)]).T
def pos(d,tt):  # heliocentric equatorial J2000 position of all objects at MJD(TT) tt (array per object ok)
    e,q=d.e.values,d.q.values; tp=d.tp.values-2400000.5; dt=tt-tp
    r_=np.full(len(d),np.nan); nu=r_.copy()
    el=e<0.9999; a=q/(1-np.where(el,e,0)); M=np.sqrt(GM/a**3)*dt; M=(M+np.pi)%(2*np.pi)-np.pi; E=np.where(np.abs(M)<.1,M,M+np.sign(M)*.85*e)
    for _ in range(60): 
        dE=(E-e*np.sin(E)-M)/(1-e*np.cos(E)); E=E-np.clip(dE,-1,1)
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(np.clip(1-e,0,None))*np.cos(E/2)); r=a*(1-e*np.cos(E))
    # near-parabolic: Barker
    pb=~el; W=1.5*np.sqrt(GM/(2*q**3))*dt; y=np.cbrt(W+np.sqrt(W*W+1)); nup=2*np.arctan(y-1/y); nu=np.where(pb,nup,nu); r=np.where(pb,q*(1+np.tan(nup/2)**2),r)
    om,w,i=np.radians(d.om.values),np.radians(d.w.values),np.radians(d.i.values); th=w+nu
    x=r*(np.cos(om)*np.cos(th)-np.sin(om)*np.sin(th)*np.cos(i)); y=r*(np.sin(om)*np.cos(th)+np.cos(om)*np.sin(th)*np.cos(i)); z=r*np.sin(th)*np.sin(i)
    return np.c_[x,y*np.cos(EPS)-z*np.sin(EPS),y*np.sin(EPS)+z*np.cos(EPS)]
def radec(d,t_tai):
    o=obs(np.array([t_tai]))[0]; tt=t_tai+32.184/86400; lt=0
    for _ in range(3):
        p=pos(d,tt-lt)-o; D=np.linalg.norm(p,axis=1); lt=D*0.0057755183
    return np.degrees(np.arctan2(p[:,1],p[:,0]))%360,np.degrees(np.arcsin(p[:,2]/D)),D
