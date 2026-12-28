"""Neighbour position (light share x separation) per year, telescope terms and path from the full fit"""
from ctl import *
g=addfov(target(),'EA.dat');t=g['t'];S,C=np.sin(g['psi']),np.cos(g['psi']);u=1/g['F']-1;v=g['fov'];_,c,p,_=run(g);w=1/np.hypot(g['s'],.1);K=np.sqrt(c/(len(t)-13))
d=S*(p[0]+p[2]*t)+C*(p[1]+p[3]*t);A=np.c_[B(g,2),(v>0)*d*d/1e3,(v<0)*d*d/1e3];q=orbit.lsq(A,g['y']-d*u,w)[0];r=g['y']-A@q
th=np.radians(282);al=S*np.sin(th)+C*np.cos(th);o=[]
for a in np.arange(-2.95,2.3,1.02):
    k=(t>=a)&(t<a+1.02);X=al[k]*u[k]*w[k];s=1/np.sqrt((X**2).sum())*K;o.append((round(t[k].mean()+2017.5,2),k.sum(),round((X*(r[k]*w[k])).sum()/(X**2).sum(),1),round(s,1)))
o=pd.DataFrame(o,columns='year passes mas err'.split());o.to_csv('years.csv',index=False);print(o.to_string());print('line: %.1f in 2014.8, %.1f in 2019.9'%tuple(np.hypot(p[0]+p[2]*T,p[1]+p[3]*T) for T in(-2.7,2.4)))
x=np.loadtxt('orbit_draws.csv',delimiter=',')
from wide import rel
T=np.arange(1990,2041.,1);R=np.array([np.hypot(*rel(z[1:12],T)[:2]) for z in x]);pd.DataFrame(np.c_[T,np.quantile(R,(.025,.5,.975),axis=0).T].round(1),columns='year low mid high'.split()).to_csv('forecast.csv',index=False)
f=np.arange(2018,2035,.05);R=np.array([np.hypot(*rel(z[1:12],f)[:2]) for z in x]);j=R.argmin(1);print('next closest pass (sky): year',np.quantile(f[j],(.05,.5,.95)).round(1),'mas',np.quantile(R.min(1),(.05,.5,.95)).round(1))
