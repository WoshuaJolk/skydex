# what inside-night slope should we measure if the true one is -0.4? noise in the bisector flattens it
import sys; sys.argv=['x','g']
from odds import *
two=[np.where(N==n)[0] for n in un if (N==n).sum()>1]
def meas(x,y):
    a=c=0
    for k in two: w=1/er[k]**2; u=x[k]-(w*x[k]).sum()/w.sum(); z=y[k]-(w*y[k]).sum()/w.sum(); q=1/(er[k]**2+36); a+=(q*u*z).sum(); c+=(q*u*u).sum()
    return a/c,c
def spread(x): return meas(x,x)[1]
g=np.random.default_rng(2); obs,c0=meas(bi,rv); noise=np.mean([spread(g.normal(0,ebi)) for _ in range(500)]); print('measured %.3f; share of the inside-night shape changes that is noise %.2f; corrected slope %.2f'%(obs,noise/c0,obs/(1-noise/c0)))
dof=sum(len(k)-1 for k in two); sig=np.sqrt(max(c0-noise,0)/np.mean([spread(g.normal(0,1,len(bi))) for _ in range(500)])); r=[]
for kk in two: r+=list(rv[kk]-np.average(rv[kk],weights=1/er[kk]**2))
sr=np.std(r)*np.sqrt(len(r)/dof); print('true shape scatter inside nights %.1f m/s; speed scatter %.1f'%(sig,sr))
for bt in(0,-.2,-.3,-.4,-.45):
    ex=np.sqrt(max(sr**2-(bt*sig)**2-np.median(er)**2,1)); m=[]
    for _ in range(3000):
        x=g.normal(0,sig,len(bi)); m.append(meas(x+g.normal(0,ebi),bt*x+g.normal(0,ex,len(bi))+g.normal(0,er))[0])
    m=np.array(m); print('true %.2f -> measured %.2f +- %.2f; share as flat as ours or flatter %.3f'%(bt,m.mean(),m.std(),(m>=obs).mean()))
