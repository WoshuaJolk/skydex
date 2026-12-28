import pandas as pd,numpy as np
from pathlib import Path
from jplephem.spk import SPK
from scipy.interpolate import CubicSpline
from astropy.time import Time
from astropy.utils import iers
import erfa
iers.conf.auto_download=False
iers.conf.auto_max_age=None
base=Path(__file__).resolve().parent
eph=SPK.open(str(base/'de440s.bsp'))
au=149597870.7;gm=.0002959122082855911;sec=206264.806247
def norm(v):return np.linalg.norm(v,axis=-1)
def unit(v):return v/norm(v)[...,None]
def axes(ra,dec):
 a,d=np.deg2rad([ra,dec]);c,s=np.cos,np.sin
 return [np.stack(l,axis=-1) for l in [[c(a)*c(d),s(a)*c(d),s(d)],[-s(a),c(a),0*a],[-c(a)*s(d),-s(a)*s(d),c(d)]]]
def ang(v):
 u=unit(v);return np.rad2deg(np.arctan2(u[...,1],u[...,0]))%360,np.rad2deg(np.arcsin(u[...,2]))
def sky(t,site):
 codes={}
 for line in (base/'obscodes.txt').read_text().splitlines():
  try:codes[line[:3]]=[float(line[a:b]) for a,b in [(4,13),(13,21),(21,30)]]
  except:pass
 tm=Time(t,format="mjd",scale='utc')
 b=tm.tdb.mjd;tt=b+2400000.5
 earth=(eph[0,3].compute(tt)+eph[3,399].compute(tt)).T/au
 lon,c,s=np.array([codes.get(k,[0]*3) for k in site]).T
 p=np.c_[c*np.cos(np.deg2rad(lon)),c*np.sin(np.deg2rad(lon)),s]*6378.137/au
 def shift(tm):
  mat=erfa.c2t06a(tm.tt.jd1,tm.tt.jd2,tm.ut1.jd1,tm.ut1.jd2,0.,0.)
  return np.einsum('nji,nj->ni',mat,p)
 ob=earth+shift(tm)
 h=.0001
 tv=((eph[0,3].compute(tt+h)+eph[3,399].compute(tt+h)).T/au+shift(Time(t+h,format='mjd',scale='utc'))-ob)/h
 return b,ob,tv,norm(p)>0
