"""Which of the daily aliases is the real period? ZTF exposures and Gaia visits. Then the colour of the fade with the neighbour removed."""
import pandas as pd,numpy as np
from astropy.timeseries import LombScargle
n=pd.read_csv('quiet_nights.csv');e=pd.read_csv('gaia_visits.csv');e=e[(e.g_flux_error/e.g_flux<.012)];m=-2.5*np.log10(e.g_flux);e['m']=m-m.median();e=e[abs(e.m)<.15]
def best(t,v,f0,w=.0006):
    F=np.linspace(f0-w,f0+w,400);p=LombScargle(t,v).power(F);return p.max(),1/F[p.argmax()]
f=1/6.366
for nm,a in(('6.366 d',f),('1-f',1-f),('1+f',1+f),('2-f',2-f),('2+f',2+f),('half period',2*f),('double period',f/2)):
    r=[best(n.t[n.b==b],n.v[n.b==b],a) for b in'gr']+[best(e.mjd,e.m,a)];print('%-14s P %.4f  power g %.3f r %.3f Gaia %.3f (P %.4f)'%(nm,1/a,r[0][0],r[1][0],r[2][0],r[2][1]),' sum',round(sum(x[0] for x in r),3))
F=np.arange(1/40,2.2,1/2000/8);pg=LombScargle(e.mjd,e.m).power(F);print('Gaia visits, share of all trial periods (0.45-40 d) with more power than near 6.366 d: %.4f'%(pg>best(e.mjd,e.m,f)[0]).mean())
rng=np.random.default_rng(2);c=[best(e.mjd,e.m,x)[0] for x in rng.uniform(1/40,.5,2000)];print('same search window at 2000 random periods: better in %.3f'%(np.array(c)>=best(e.mjd,e.m,f)[0]).mean())
Z=pd.read_csv('ztf_dr24_photometry.csv');N={b:Z[Z.band==b].groupby(Z.heliocentric_mjd.round()).agg(t=('heliocentric_mjd','mean'),m=('fading_mag','median')) for b in'gr'};j=N['g'].rename(columns=dict(t='tg',m='g')).join(N['r'].rename(columns=dict(t='tr',m='r')),how='inner');E=j[(j.tr>59478)&(j.tr<59866)]
def tls(x,y):a,b,c=(x*x).sum(),(x*y).sum(),(y*y).sum();return (c-a+np.hypot(c-a,2*b))/(2*b)
fr=10**(-.4*(21.09-17.72));fg=10**(-.4*(24.42-19.27));co=lambda m,q:-2.5*np.log10((10**(-.4*m)-q)/(1-q));E['r2']=co(E.r,fr);E['g2']=co(E.g,fg)
for nm,k in(('all, r 0.1 to 1.5',E.r.between(.1,1.5)),('autumn 2021',E.r.between(.1,1.5)&(E.tr<59600)),('Jun-Aug 2022',E.r.between(.1,1.5)&E.tr.between(59700,59803)),('Aug-Oct 2022',E.r.between(.1,1.5)&(E.tr>59803)),('shallow r<.5',E.r.between(.1,.5)),('deep .7-1.5',E.r.between(.7,1.5))):
    o=[]
    for a,b in(('r','g'),('r2','g2')):x,y=E[a][k].values,E[b][k].values;o+=[tls(x,y),np.std([tls(x[i],y[i]) for i in rng.integers(0,len(x),(400,len(x)))])]
    print('g/r %-20s n %d  as measured %.2f+-%.2f  neighbour removed %.2f+-%.2f'%(nm,k.sum(),*o))
print('neighbour share of normal r light %.3f; depth 3.19 -> star alone'%fr,co(3.19,fr),'for 0.2 mag fainter/brighter neighbour',co(3.19,fr/1.2),co(3.19,min(.0529,fr*1.2)))
def ccm(l,Rv):
    x=1000/l;y=x-1.82;k=x>=1.1;a=np.where(k,np.polyval([.32999,-.77530,.01979,.72085,-.02427,-.50447,.17699,1],y),.574*x**1.61);b=np.where(k,np.polyval([-2.09002,5.30260,-.62251,-5.38434,1.07233,2.28305,1.41338,0],y),-.527*x**1.61);return a+b/Rv
L=np.arange(330.,1090.);FI={b:np.loadtxt(f'z_{b}.txt') for b in'gr'};S=L**-5/(np.exp(1.43878e7/L/5300)-1)*L*10**(-.4*2.7*ccm(L,3.1));A=lambda b,k,a:-2.5*np.log10((S*np.interp(L,FI[b][:,0]/10,FI[b][:,1],0,0)*10**(-.4*a*k)).sum()/(S*np.interp(L,FI[b][:,0]/10,FI[b][:,1],0,0)).sum())
print({n:round(float(A('g',f(L),.7)/A('r',f(L),.7)),2) for n,f in(('grey',lambda l:l*0+1),('soot',lambda l:650/l),('R5.5',lambda l:ccm(l,5.5)),('R3.1',lambda l:ccm(l,3.1)),('R2.1',lambda l:ccm(l,2.1)))})
