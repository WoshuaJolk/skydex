"""Would wrong data fit one orbit as well? Proper-motion change turned by 90/180/270 degrees; dip times of 1990-2004 swapped"""
import wide as W
from wide import *
H=np.array([5.2,.56]);HG=np.array([3.221,.544])
def f0(p,rot,oc):
    f3,F3=p[6],p[7];o,tr,pr=W.res(p,1);c,s=np.cos(rot),np.sin(rot);Ro=np.array([[c,s],[-s,c]])
    o=o.copy();o[4:6]+=(H-(pmG+Ro@(H-pmG)))/.45;o[6:8]+=(HG-(pmG+Ro@(HG-pmG)))/.03
    z=-f3*rel(p,Y)[2]*499.005/60;r=oc-z;W1=1/eOC;AA=np.c_[np.ones(17),Y-2017]*W1[:,None];tr=r*W1-AA@np.linalg.lstsq(AA,r*W1,rcond=None)[0];return np.r_[o,tr,pr]
def job(a):
    s,rot,k=a;oc=OC.copy()
    if k=='swap':oc[[0,1,2,3,4,5]]=OC[[4,5,0,1,2,3]]
    if k=='nomove':oc=OC*0
    R=np.random.default_rng(s);x=[np.exp(R.uniform(np.log(18),np.log(200))),R.uniform(0,.8),R.uniform(-.95,.95),R.uniform(0,6.28),R.uniform(0,6.28),R.uniform(-.5,.5),R.uniform(.2,.6),R.uniform(.45,.75),R.uniform(5,13),3,.5]
    return 2*least_squares(f0,x,bounds=(lo,hi),x_scale=[20,.2,.3,1,1,.2,.1,.1,2,1,1],max_nfev=80,args=(np.radians(rot),oc)).cost
if __name__=='__main__':
    with Pool(9) as P_:
        for nm,rot,k in(('real data',0,''),('proper-motion change turned 90',90,''),('turned 180',180,''),('turned 270',270,''),('dip times swapped between epochs',0,'swap')):
            print('%-34s best chi2 %.1f'%(nm,min(P_.map(job,[(i,rot,k) for i in range(108)],chunksize=3))),flush=True)
