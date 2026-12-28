"""Star list for the fits: 2MASS K<12.6 plus VVV stars down to K 15 (not already in 2MASS)"""
import numpy as np
C=np.loadtxt('cat.txt');V=np.loadtxt('vvv.txt');cd=np.cos(np.radians(36.714));X=(C[:,0]-263.59529)*cd*3600;Y=(C[:,1]+36.71401)*3600
add=[v for v in V if np.isfinite(v[6]) and v[6]<15 and np.hypot(X-v[0],Y-v[1]).min()>2.5 and np.hypot(v[0],v[1])>2]
print(len(add),'VVV stars added');np.savetxt('cat2.txt',np.r_[np.c_[X,Y,C[:,2:5]],[[v[0],v[1],v[4],v[5],v[6]] for v in add]],fmt='%.3f')
