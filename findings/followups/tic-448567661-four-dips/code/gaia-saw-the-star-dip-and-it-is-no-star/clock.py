"""Which clocks fit four TESS dips and the four Gaia visits near them?"""
import numpy as np
from scipy.optimize import least_squares
n=np.array([-42,-25,0,1]);t=np.array([2367.4505,3069.5407,4101.6425,4142.9242]);e=np.array([.0053,.0061,.0027,.0056])
for jit in(0,60/1440):
    w=1/(e**2+jit**2);A=np.c_[np.ones(4),n];C=np.linalg.inv(A.T@(A*w[:,None]));c=C@(A.T@(w*t));r=(t-A@c)*24;print('straight clock, extra scatter %d min: T0 %.4f P %.5f +- %.5f, late (h) %s'%(jit*1440,*c,C[1,1]**.5,r.round(2)));
    for m in(-59,-94):print('   cycle %d expected at %.3f +- %.3f'%(m,c[0]+m*c[1],(np.array([1,m])@C@np.array([1,m]))**.5))
c0=c;half=3.3
print('hours from the clock: dip visit %.2f, normal visit after %.2f; normal visits of 2015: %.2f %.2f'%tuple((x-(c0[0]+m*c0[1]))*24 for x,m in((1665.7474,-59),(1665.9236,-59),(220.9075,-94),(220.9815,-94))))
lo=(1665.7474-half/24-(c0[0]-59*c0[1]))*24;hi=(1665.9236-half/24-(c0[0]-59*c0[1]))*24;print('middle of the 2019 dip lies %.1f to %.1f h late'%(lo,hi));a=[(x-(c0[0]-94*c0[1]))*24 for x in(220.9075,220.9815)];print('middle of the July 2015 dip (cycle -94) is before %.1f h or after %.1f h'%(a[0]-half,a[1]+half))
# other whole-number choices for the dip count between dips: the period near 41.28 is fixed by the last pair; divisions tested against the data gaps
import glob,json
T=[];
for f in glob.glob('tc/*.npz'):T.append(np.load(f)['t']-56999.5)
T=np.sort(np.concatenate(T))
for k in range(1,9):
    p=c0[1]/k;m=np.arange(-70*k,3*k);x=c0[0]+m*p;cov=[(j,((abs(T-a)<2.5/24).sum()>6)) for j,a in zip(m,x)];z=[j for j,v in cov if v and j%k];print('period 41.28/%d = %.3f d: other dip times with TESS data: %d'%(k,p,len(z)),[round(c0[0]+j*p,1) for j in z][:6])
