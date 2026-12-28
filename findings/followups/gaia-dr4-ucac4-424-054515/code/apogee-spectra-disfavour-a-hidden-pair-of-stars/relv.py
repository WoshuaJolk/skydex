"""Orbit of UCAC4 424-054515 rebuilt from the entry (P, e, K and its three predicted speeds) and the five APOGEE speeds -> speed of the unseen companion relative to the giant on each APOGEE date"""
import numpy as np
from scipy.optimize import least_squares
y=lambda jd:2000+(jd-2451545)/365.25
T=np.array([2455965.871,2456407.616,2456643.998,2456644.998,2456654.005]);V=np.array([9.843,1.859,-.519,-.490,-.362])
tp=np.array([2027.085,2027.246,2028.25]);vp=np.array([6.71,8.71,20.39]);ep=np.array([.77,.88,.36])
def rv(t,q):
    P,e,K,g,w,t0=q;M=2*np.pi*((t-t0)/P%1);E=M+e*np.sin(M)
    for _ in range(60):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return g+K*(np.cos(n+w)+e*np.cos(w))
def res(q):return np.r_[(rv(y(T),q)-V)/.15,(rv(tp,q)-vp)/ep,(q[0]-8.665)/.072,(q[1]-.3865)/.0095,(q[2]-11.772)/.202]
b=min((least_squares(res,[8.665,.3865,11.77,g,w,t0]) for g in(5,10) for w in np.arange(0,6.3,.8) for t0 in np.arange(2010,2019,1.)),key=lambda r:r.cost)
print('chi2 %.1f'%(2*b.cost),dict(zip('P e K gamma w T0'.split(),b.x.round(3))));g=b.x[3]
C=np.linalg.pinv(b.jac.T@b.jac);print('gamma error %.2f'%C[3,3]**.5)
for m1,m2 in((1.181,1.446),(1.10,1.386),(1.255,1.512)):print(m1,m2,'companion - giant:',(-(V-g)*(1+m1/m2)).round(1),'mean %.1f'%(-(V-g)*(1+m1/m2)).mean())
