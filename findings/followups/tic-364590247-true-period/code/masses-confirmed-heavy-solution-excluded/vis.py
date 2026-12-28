"""Velocities of both stars at each visit near the eclipse, each measured alone with the star spectrum found from the OTHER visits"""
from orb import *
from scipy.optimize import least_squares
import json,multiprocessing as mp
p=[40.8,42.6,.7835,np.radians(44.7),23.,.477];g=((T-T0+P/2)%P)-P/2;K=np.where(abs(g)<20)[0];a1,a2=vels(p)
def one(k):
    s=like(p,use=[j for j in range(len(T)) if j!=k],out=True)[1];o=OK[k];gr=np.arange(N)
    def rs(v):
        h=0
        for u,a in((v[0],1-p[5]),(v[1],p[5])):i,f=lin(u);h=h+a*(s[i[o]]*(1-f[o])+s[i[o]+1]*f[o])
        return (Y[k][o]-h)*np.sqrt(W[k][o])
    B=min((least_squares(rs,[a1[k]+d,a2[k]-d],diff_step=1e-2,x_scale=5) for d in(-8,-3,0,3,8)),key=lambda r:r.cost);e=np.sqrt(np.diag(np.linalg.inv(B.jac.T@B.jac)));return k,*(B.x-23),*e
if __name__=='__main__':
    with mp.Pool(8) as q:R=q.map(one,K,chunksize=1)
    c=0;import os
    for k,u,v,a,b in R:print('day %+.2f  star 1 %+.1f +- %.1f (orbit %+.1f)  star 2 %+.1f +- %.1f (orbit %+.1f)'%(g[k],u,a,a1[k]-23,v,b,a2[k]-23));c+=((u-a1[k]+23)/a)**2+((v-a2[k]+23)/b)**2
    print('chi2 %.1f for %d velocities'%(c,2*len(R)));j=json.load(open("orbplot.json")) if os.path.exists("orbplot.json") else {};f=lambda i:sorted([round(float(g[r[0]]),2),round(float(r[1+i]),1),round(float(r[3+i]),1)] for r in R);j['d1'],j['d2']=f(0),f(1);json.dump(j,open('orbplot.json','w'))
