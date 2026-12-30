import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[k]='1'
import numpy as np
from scipy.fft import fft
from astropy.timeseries import LombScargle
from pathlib import Path
import json,time,sys
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize_scalar
from numba import njit
L=Path('../../outputs/Review452')
@njit(cache=False,nogil=True)
def power(a,b,c,n):
 p=np.zeros(n,dtype=np.float32)
 for j in range(n):
  k=(j-n//2)%(2*n)
  u=a[k].real;v=a[k].imag;cc=.5*(1+c[k].real)-u*u;ss=.5*(1-c[k].real)-v*v;cs=.5*c[k].imag-u*v
  x=b[k].real;y=b[k].imag
  det=cc*ss-cs*cs
  if det>1e-5:p[j]=(ss*x*x+cc*y*y-2*cs*x*y)/det
 return p
def kernel(x,N):
 j=np.arange(-8,10);u=x[:,None]-np.floor(x)[:,None]-j
 s=np.ones_like(u)
 for k in j:s*=np.where(j==k,1,(u+j-k)/np.where(j==k,1,j-k))
 return ((np.floor(x)[:,None].astype(np.int64)+j)%N).ravel(),s.astype('f')
def search(t,y,e,lo,hi,osamp=4):
 span=np.ptp(t);t=t-t[0]
 ls=LombScargle(t,y,e)
 wt=e**-2;wt/=wt.sum();v=y-wt@y;wy=wt*v/np.sqrt(wt@(v*v))
 npts=int(np.ceil(span*(hi-lo)*osamp))
 size=min(262144,max(4096,2**int(np.ceil(np.log2(npts)))))
 cycles=int(np.ceil(npts/size));n=int(np.ceil(npts/cycles));df=(hi-lo)/(cycles*n)
 ids,h=kernel(t*(2*size*df),2*size);ids2,h2=kernel(t*(4*size*df),2*size)
 def fftsum(weights,d,k):
  a=np.zeros(2*size,dtype='F')
  np.add.at(a,d,(k*weights[:,None]).ravel())
  return fft(a,overwrite_x=True)
 peaks=[]
 for i in range(cycles):
  f0=lo+df*(i*n+size//2)
  z=np.exp(-2j*np.pi*f0*t)
  p=power(fftsum(wt*z,ids,h),fftsum(wy*z,ids,h),fftsum(wt*z*z,ids2,h2),size)[:n]
  for k in range(3):
   m=p.argmax();peaks.append((float(p[m]),lo+(i*n+m)*df))
   p[max(0,m-4):m+5]=0
 seeds=np.array([f for pp,f in sorted(peaks,reverse=True)[:9]])
 freq=(seeds[:,None]+np.linspace(-1,1,15)*df).ravel();freq=freq[(freq>=lo)&(freq<=hi)]
 pv=ls.power(freq,method='cython');ix=np.argsort(-pv);winner=freq[ix[0]]
 second=next((j for j in ix if abs(freq[j]-winner)*span>1),None)
 r=minimize_scalar(lambda f:-ls.power(f,method='cython'),bounds=(max(winner-.2*df,lo),min(winner+.2*df,hi)),method='bounded',options={'xatol':1.e-10})
 return float(r.x),float(-r.fun),float(freq[second])if second!=None else 0.,float(pv[second])if second!=None else 0.
