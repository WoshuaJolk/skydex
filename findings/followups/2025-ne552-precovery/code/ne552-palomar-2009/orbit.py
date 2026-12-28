import json
"""Propagate a barycentric orbit with frozen JPL geometry and fit to subsets."""

import ctypes as c
import numpy as np
import pandas as pd
from pathlib import Path
import subprocess, tempfile

with tempfile.TemporaryDirectory() as stage:
    lib = Path(stage) / "particle.so"
    subprocess.run(
        ["c++", "-O3", "-std=c++17", "-fPIC", "-shared", "engine.cpp", "-o", str(lib)],
        check=True,
    )
    eng = c.CDLL(str(lib)).integrate
arr = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
eng.argtypes = [arr, c.c_double, c.c_int, c.c_int, arr, arr, c.c_int, arr, arr, arr]
eng.restype = None
import json

from geom import *
import seed
from scipy.optimize import least_squares
from datetime import date
step=10.;lo=-950;hi=70
def setup():
 grid=61200+2400000.5+np.arange(lo*2,hi*2+1)*step/2
 return np.stack([eph[0,k].compute(grid).T/au for k in [10,1,2,3,4,5,6,7,8]],axis=1).reshape(len(grid),27).copy()
pp=setup()
gmarr=seed.GM.copy()
def calc(s,t,ob):
 z=np.zeros_like(ob)
 eng(np.ascontiguousarray(s),step,lo,hi,pp,gmarr,len(t),np.ascontiguousarray(t-61200),np.ascontiguousarray(ob),z)
 return z
def predict(s,mjd,code=None):
 tt=np.atleast_1d(mjd)
 if code is None:
  d=tt+2400000.5+.00080
  ob=(eph[0,3].compute(d)+eph[3,399].compute(d)).T/au
  return calc(s,tt+.00080,ob)
 t,ob,v,ok=sky(tt,[code]*len(tt))
 assert ok.all()
 return calc(s,t,ob)
def extract(txt):
 data=[]
 for l in txt.splitlines():
  if len(l)<80 or l[14]=='s':continue
  t=(date(int(l[15:19]),int(l[20:22]),1)-date(1858,11,17)).days+float(l[23:32])-1
  ra=(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600)*15
  dec=(-1 if l[44]=='-' else 1)*(int(l[45:47])+int(l[48:50])/60+float(l[51:56])/3600)
  data.append([t,l[77:80],ra,dec,l[65:70].strip(),l[70:71]])
 return pd.DataFrame(data,columns='mjd site ra dec mag band'.split())
def fit(q,start,sig=.09,prior=True):
 tm,ob,v,ok=sky(q.mjd.values,q.site);assert ok.all()
 x,y,z=axes(q.ra.values,q.dec.values)
 def cost(s,res=False):
  p=calc(s,tm,ob)-x
  r=np.c_[(p*y).sum(1),(p*z).sum(1)]*sec
  if res:return r
  c=(r/np.broadcast_to(sig,len(r))[:,None]).flatten()
  return np.r_[c,(s-start)/np.r_[5,5,5,.00045,.00045,.00045]] if prior else c
 a=least_squares(cost,start,x_scale='jac',max_nfev=90,xtol=1.e-12)
 return a.x,cost(a.x,True),a.jac
def seeds():
 d=pd.read_csv('mpc.csv');w=d[(d.H<5.7)&(d.opp<=2)&(d.H>1)].sort_values('H').copy()
 st=(seed.start(w).reshape(-1,3)@seed.ROT).reshape(-1,6)
 return dict(zip(w.name.str.replace(' ',''),st))
def load(n):return extract(json.loads(Path('archive',n+'.json').read_text())[0]['OBS80'])
def pert(jac):
 u,s,v=np.linalg.svd(jac,full_matrices=False)
 return v/s[:,None]
