import numpy as np
from scipy.optimize import least_squares
from pathlib import Path
import pandas as pd
def cyclefit(t,v,err,n):
    # Reference phase at each of the two negative velocities, plus an integer
    # number of cycles between them. Variable projection solves gamma, K and omega.
    t1,t2=t[v<0]
    def model(p):
        m1,m2,e=p
        per=(t2-t1)/(n+m2-m1)
        w=((t-t1)/per+m1+.5)%1-.5
        M=2*np.pi*w
        E=np.pi*np.sign(M)
        for _ in range(15):
            E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
        co=(np.cos(E)-e)/(1-e*np.cos(E))
        si=np.sqrt(1-e*e)*np.sin(E)/(1-e*np.cos(E))
        X=np.column_stack([np.ones(len(t)),co+e,si])/err[:,None]
        b=np.linalg.lstsq(X,v/err,rcond=None)[0]
        return X@b-v/err,per,np.hypot(*b[1:]),b[0],np.rad2deg(np.arctan2(-b[2],b[1]))%360
    fits=[]
    for m1,m2 in [(0,.02),(0,-.02),(0,.004),(0,-.004),(-.007,.01),(.007,-.01)]:
        a=least_squares(lambda p:model(p)[0],[m1,m2,.82 if abs(m2)>.005 else .94],bounds=([-.15,-.15,.05],[.15,.15,.989]),max_nfev=100)
        s,P,K,g,w=model(a.x)
        fits.append((s@s,P,a.x[2],K,g,w,((t1-P*a.x[0]+P/2)%P)-P/2))
    return min(fits)
