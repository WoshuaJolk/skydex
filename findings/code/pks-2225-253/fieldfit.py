import numpy as np
from astropy.io import fits
def data(f):
 h=fits.open(f)[0];d=h.data
 a=d.data.squeeze()
 freq=h.header['CRVAL4']+h.header['CDELT4']*(1+np.arange(a.shape[1])-h.header['CRPIX4'])
 i,j=np.where(a[:,:,2]>0)
 xyz=np.stack([d.par(k)[i] for k in ['UU','VV','WW']],axis=1)*freq[j,None]
 return xyz,1000*(a[i,j,0]+1j*a[i,j,1]),d.par('BASELINE')[i],d.par('DATE')[i],freq[j]
def fit(xyz,z,freq,sign=1,n=20,offset=[.771,-1.094],show=False):
 a=np.loadtxt('C810.csv',skiprows=1,delimiter=',')
 a=a[a[:,5]>1][:n]
 lm=np.vstack(([offset[0]/206265,offset[1]/206265,0],a[:,2:5]))
 p=xyz@lm.T
 A=np.exp(sign*2j*np.pi*p)*np.sinc(p*8e6/freq[:,None])
 X=np.vstack([A.real,A.imag]);y=np.r_[z.real,z.imag]
 co=np.linalg.lstsq(X,y,rcond=None)[0]
 res=z-A@co
 if show:print('coeff',co[:9].round(2),'rms',np.std(z).round(2),np.std(res).round(2))
 return co[0],np.std(res)/(2*len(z))**.5,res+A[:,0]*co[0]
if __name__=='__main__':
 for f in ['1352','1416']:
  xyz,z,bl,t,fr=[np.concatenate(m) for m in zip(*[data(f'd{d}/i.{f}.fits') for d in [28,29]])]
  print(f,'raw',z.mean(),np.percentile(abs(z),[50,99,100]))
  for s in [1,-1]:fit(xyz,z,fr,s,20,show=True)
