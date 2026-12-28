"""TIC 435235950: velocity period without the dip clock, chance level, and the light waves (spots) in Gaia and TESS"""
import numpy as np,pandas as pd,sys
from astropy.timeseries import LombScargle as LS
from multiprocessing import Pool
from rvfit import rv
from g import rd
d=rv('2813440493572665088');d=d[d.rv_validity_flag];t,v,e=d.t.values,d.v.values,d.e.values;F=np.arange(.0005,2,.00005)
def mx(s):
    r=np.random.default_rng(s);k=r.permutation(len(v));return LS(t,v[k],e[k]).power(F).max()
if __name__=='__main__':
    p=LS(t,v,e).power(F,normalization='standard');o=np.argsort(p)[::-1];P=[]
    for i in o:
        if all(abs(F[i]-f)>.0008 for f,_ in P):P.append((F[i],p[i]))
        if len(P)>11:break
    with Pool(8) as q:M=np.array(q.map(mx,range(400)))
    print('velocity periods:',[(round(1/f,4),round(a,3)) for f,a in P],'shuffled: 50%% %.3f 99%% %.3f'%tuple(np.percentile(M,[50,99])))
    for f,_ in P[:4]:
        x=2*np.pi*t*f;A=np.c_[np.ones(len(t)),np.sin(x),np.cos(x)];w=e**-2.;c=np.linalg.lstsq(A*np.sqrt(w)[:,None],v*np.sqrt(w),rcond=None)[0];print('  P %.4f K %.1f chi2 %.1f'%(1/f,np.hypot(*c[1:]),(w*(v-A@c)**2).sum()))
    g=rd('2813440493572665088');p=LS(g.t,g.g,g.eg).power(np.arange(.005,3,.0001));f=np.arange(.005,3,.0001);print('Gaia light:',[(round(1/f[i],3),round(p[i],2)) for i in np.argsort(p)[::-1][:400] if p[i]==p[max(0,i-60):i+60].max()][:6])
