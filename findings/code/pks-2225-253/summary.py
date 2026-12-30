from fit import centres
from measure import *
import pandas as pd
a=pd.read_csv('fits.csv')
def get(m,r=0):
 return a[(a.method==m)&(a.radius==r)][['east','north']].values
def centre(m,r=0):return np.median(get(m,r),axis=0)
def coord(c):
 return ref.spherical_offsets_by(*(c/3600*__import__('astropy.units',fromlist=['deg']).deg))
if __name__=='__main__':
 for m,r in [('peak',0),('rotation',3),('rotation',5),('gaussian',3),('rotation',12),('ellipse',7),('ellipse',9)]:
  c=centre(m,r);pos=coord(c);print(m,r,np.round(c,4),pos.ra.deg,pos.dec.deg,pos.to_string('hmsdms',precision=3),np.linalg.norm(c-radio),np.linalg.norm(get(m,r)-radio,axis=1).round(3))
