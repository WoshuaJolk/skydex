"""Do the fades of 2014 and 2020 have the same shape, and which dust law links their colours?"""
import csv,numpy as np,pandas as pd
from scipy.optimize import least_squares
z=[(float(r['heliocentric_mjd']),float(r['fading_mag'])) for r in csv.DictReader(open('ztf_dr24_photometry.csv')) if r['band']=='r'];z=np.array(sorted(z));k=np.round(z[:,0]);R=np.array([(z[k==q,0].mean(),np.median(z[k==q,1])) for q in np.unique(k)])
N=R[(R[:,0]<59060)|(R[:,0]>59345)];off=np.median(N[:,1]);sp=N[:,1].std();print('r outside the fade: median %.2f, scatter %.2f'%(off,sp))
F=R[(R[:,0]>59060)&(R[:,0]<59345)]
# running mean over the fade
t0=np.arange(59040,59366,1.);T=np.array([(F[:,1]*np.exp(-.5*((F[:,0]-t)/6)**2)).sum()/np.exp(-.5*((F[:,0]-t)/6)**2).sum() if (np.exp(-.5*((F[:,0]-t)/6)**2)).sum()>1e-3 else np.nan for t in t0]);g=np.isfinite(T);T=np.interp(t0,t0[g],T[g])-off
# effective wavelengths for a red giant behind dust (BP - RP = 3)
L=np.arange(330,1090,1.);Fl={b:np.loadtxt(f'f_{b}.txt') for b in('Gbp','G','Grp')};Fl['r']=np.loadtxt('z_r.txt');Fl['g']=np.loadtxt('z_g.txt')
s=L**-5./(np.exp(1.43878e7/L/3000)-1)*10**(-.4*2.8*(550/L)**1.3);lam={b:(s*np.interp(L,v[:,0]/10,v[:,1],0,0)*L*L).sum()/(s*np.interp(L,v[:,0]/10,v[:,1],0,0)*L).sum() for b,v in Fl.items()};lam.update(z=870.,y=962.,W1=3350.,W2=4600.)
print('mean wavelength (nm)',{b:round(v) for b,v in lam.items()})
D=[];n=lambda b,m:D.append((b,*m))
for r in csv.DictReader(open('ps1.csv')):
    b=' grizy'[int(r['filterID'])];t=float(r['obsTime'])
    if b in'zy' and float(r['psfQfPerfect'])>.85 and 56700<t<56900:n(b,(t,-2.5*np.log10(float(r['psfFlux']))+8.9-{'z':12.595,'y':12.24}[b],.12))
d=pd.read_csv('gaia_visits.csv');M={b:25-2.5*np.log10(d[c]) for b,c in(('G','g_flux'),('Gbp','bp_flux'),('Grp','rp_flux'))};o=d.mjd>57050
nb={b:(np.nanmedian(m[o]),np.nanstd(m[o])) for b,m in M.items()};print('Gaia normal level and scatter',{b:(round(v[0],2),round(v[1],2)) for b,v in nb.items()})
for i in np.flatnonzero(d.mjd<57000):
    for b in('Gbp','Grp'):n(b,(d.mjd[i],M[b][i]-nb[b][0],nb[b][1]))
sh=1/(1+10**(-.4*(9.729-9.443)));print('share of the star in the WISE light, from 2MASS K: %.2f'%sh);W=lambda m:-2.5*np.log10(1-(1-10**(-.4*m))/sh)
w14=[('W1',56936.5,W(.172),.05/sh),('W2',56936.5,W(.169),.04/sh)];w20=[('W1',59106.8,W(.126),.05/sh),('W2',59106.8,W(.098),.04/sh)]
D+=w14;D=[x for x in D];S=2340.
def pred(b,t,S,be,A):return A*np.interp(t+S,t0,T)*(lam['r']/lam[b])**be
def res(p,D=D):return np.array([(m-pred(b,t,p[0],p[1],p[2]))/e for b,t,m,e in D]+[(m-pred(b,t,0,p[1],1))/e for b,t,m,e in w20])
q=least_squares(res,[2340,1.,1.]);C=np.linalg.inv(q.jac.T@q.jac)**.5 if 0 else np.sqrt(np.diag(np.linalg.inv(q.jac.T@q.jac)))
print('shift %.1f +- %.1f days, exponent of the dust law %.2f +- %.2f, depth 2014/2020 %.2f +- %.2f, chi2 %.1f for %d values'%(*[v for a in zip(q.x,C) for v in a],2*q.cost,len(D)+2))
for b,t,m,e in D:print('  2014 %-3s %.1f measured %.2f +- %.2f, 2020 curve moved: %.2f'%(b,t,m,e,pred(b,t,*q.x)))
for b,t,m,e in w20:print('  2020 %-3s %.1f measured %.2f +- %.2f, model %.2f'%(b,t,m,e,pred(b,t,0,q.x[1],1)))
for nm,be in(('grey',0.),('fine soot',1.),('interstellar',1.6)):
    y=least_squares(lambda p:res([p[0],be,p[1]]),[2340,1.]);u=least_squares(lambda p:res([p[0],be,1.]),[2340.]);print('%-13s exponent %.1f: chi2 %.1f (depth ratio %.2f), with equal depth %.1f'%(nm,be,2*y.cost,y.x[1],2*u.cost))
# is one law enough without WISE?
nw=[x for x in D if x[0][0]!='W'];y=least_squares(lambda p:np.array([(m-pred(b,t,*p))/e for b,t,m,e in nw]),[2340,1.,1.]);c=np.sqrt(np.diag(np.linalg.inv(y.jac.T@y.jac)));print('without WISE: shift %.1f +- %.1f, exponent %.2f +- %.2f, depth ratio %.2f +- %.2f, chi2 %.1f for %d'%(*[v for a in zip(y.x,c) for v in a],2*y.cost,len(nw)))
# time reversed curve, and stretched curves
for nm,f in(('reversed in time',-1.),('stretched by 1.3',1.3),('shrunk by 0.7',.7)):
    c0=59168.;pr=lambda b,t,S,be,A:A*np.interp(c0+(t+S-c0)/f,t0,T)*(lam['r']/lam[b])**be
    best=min((least_squares(lambda p:np.array([(m-pr(b,t,*p))/e for b,t,m,e in nw]+[(p[1]-1)/.3]),[s0,1.,1.]).cost*2 for s0 in(2300,2340,2380)));print('  2020 curve %s: chi2 %.1f'%(nm,best))
import json;json.dump(dict(r=[[round(a,1),round(b-off,3)] for a,b in F],m=[[float(a),round(float(b),3)] for a,b in zip(t0[::5],T[::5])],D=[[b,round(t+q.x[0],1),round(float(m*(lam[b]/lam['r'])**q.x[1]),3)] for b,t,m,e in nw]),open('plot.json','w'))
