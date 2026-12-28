"""Dust colour from Pan-STARRS alone (2010 against 2013), limit on warm dust from WISE, speed of the deep dip"""
import pandas as pd,numpy as np
from astropy.io import ascii
rng=np.random.default_rng(1)
o=pd.read_csv('level.csv');o=o[o.survey=='PS1'];lam=dict(g=481.,r=617.,i=752.,z=866.,y=962.);D={}
for b in'grizy':
    x=o[o.band==b];a=x[x.year<2011.1];c=x[(x.year>2013.4)&(x.year<2014)];w=lambda q:np.average(q.mag,weights=1/(q.zero**2+.008**2));D[b]=(w(c)-w(a),np.hypot(.010/len(a)**.5,.010/len(c)**.5));print('PS1 %s: 2013 minus 2010 %+.3f +- %.3f'%(b,*D[b]))
B=np.array(list(D));y=np.array([D[b][0] for b in B]);e=np.array([D[b][1] for b in B]);L=np.array([lam[b] for b in B])
def ft(y):
    be=np.arange(0,5,.02);q=[]
    for p in be:m=(L/617)**-p;s=(y*m/e**2).sum()/(m*m/e**2).sum();q.append((((y-s*m)/e)**2).sum())
    i=int(np.argmin(q));return be[i],q[i],q
b,c,q=ft(y);sd=np.std([ft(y+e*rng.normal(size=5))[0] for _ in range(300)]);print('power of the wavelength law: -%.2f +- %.2f, chi2 %.1f for 5 colours; power -1: chi2 %.1f; grey %.1f'%(b,sd,c,q[50],q[0]))
def ccm(l,R):
    x=1000/l;t=x-1.82;k=x>=1.1;a=np.where(k,np.polyval([.32999,-.77530,.01979,.72085,-.02427,-.50447,.17699,1],t),.574*x**1.61);d=np.where(k,np.polyval([-2.09002,5.30260,-.62251,-5.38434,1.07233,2.28305,1.41338,0],t),-.527*x**1.61);return a+d/R
for R in(5.5,3.1,2.5,2.1,1.7):m=ccm(L,R);s=(y*m/e**2).sum()/(m*m/e**2).sum();print('  interstellar R %.1f chi2 %.1f'%(R,(((y-s*m)/e)**2).sum()))
t=pd.concat([ascii.read('neo.tbl',format='ipac').to_pandas(),ascii.read('mep.tbl',format='ipac').to_pandas().rename(columns=lambda c:c.replace('_ep',''))]);t=t[(t.w1sigmpro<.2)]
for c in('w1mpro','w2mpro'):
    V=[]
    for k,x in t.groupby((t.mjd/20).round()):
        z=x[c].dropna()
        if len(z)>6:V.append((x.mjd.mean(),z.median(),1.25*1.48*np.median(abs(z-z.median()))/len(z)**.5))
    V=np.array(V);w=lambda k:(np.average(V[k,1],weights=V[k,2]**-2.),max((1/(V[k,2]**-2.).sum())**.5,V[k,1].std()/k.sum()**.5));du=(V[:,0]>56100)&(V[:,0]<59105);cl=(V[:,0]>59240);old=V[:,0]<55700
    a,b_,d=w(du),w(cl),w(old);dd=a[0]-b_[0];ee=np.hypot(a[1],b_[1]);print(c,'dusty 2014-2020 %.3f(%.3f), clear 2021-2024 %.3f(%.3f), 2010 %.3f(%.3f); dusty minus clear %+.3f +- %.3f'%(*a,*b_,*d,dd,ee))
    if c=='w2mpro':
        lim=10**(.4*max(-(dd-2*ee),0))-1;print('  extra light in W2 below %.1f%% (2 sigma)'%(100*lim))
        g=lambda T:(lambda x:x**4/(np.exp(x)-1))(14388/4.6/T)
        for T in(300,500,800,1200):print('   dust at %d K: takes up less than %.2f%% of the light of the star'%(T,100*lim*g(4450)/g(T)))
print('deep dip, light left in r: 59115.278 %.3f, 59115.371 %.3f; in g: 59115.227 %.3f, 59115.272 %.3f'%tuple(10**(-.4*x) for x in(2.789,2.229,4.593,3.945)))
R=.72;v=(10**(-.4*2.229)-10**(-.4*2.789))/(.0924)*np.pi/2*R*6.957e5/86400;print('smallest speed of a sharp edge across a star of %.2f Rsun: %.1f km/s'%(R,v))
