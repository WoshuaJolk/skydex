"""One bright star as the companion (A stars included), share of orbits above some masses, speeds expected in 2027-2028, points for the plot"""
from plant import *
import csv
rows=[l.split() for l in open('mam.txt')];h=next(r for r in rows if r and r[0]=='#SpT');T=[r for r in rows if len(r)>25 and re.match(r'^[AFGK][\d.]+V$',r[0])];n=lambda s:float(s) if re.match(r'^-?[\d.]+$',s) else np.nan
t=np.array([[n(r[h.index('Msun')]),n(r[h.index('M_G')])] for r in T]);t=t[np.isfinite(t).all(1)];t=t[t[:,0].argsort()];d=dat(1,None,V12);x=np.load('best.npy')
c0=job(('',d,'dark',.6,None,None,PR,[x],None))[1];o=[]
for m in np.arange(1.6,3.01,.1):
    L1=10**(-.4*.338);L2=10**(-.4*np.interp(m,*t.T));F=L2/(L1+L2);b=1-F*(1.25+m)/m
    f=min((least_squares(lambda q:res(np.r_[q[:6],m,q[6]],d,'free',PR,.6,b),np.r_[y[:6],1.25],bounds=(np.r_[LL[:6],LL[7]],np.r_[HH[:6],HH[7]]),x_scale=[.05,.05,.2,.2,.1,.05,.1],max_nfev=60) for y in(x,np.r_[x[0]-.08,x[1:]])),key=lambda z:z.cost);o.append((2*f.cost-c0,m,F,b))
print('one normal star, best: chi2 %+.1f at mass %.1f, light share %.2f, ratio %.2f'%min(o))
A=np.load('A1.npy');print('companion above 2.2: %.0f%%, above 2.5: %.0f%%, above 2.8: %.0f%%, above 3: %.1f%%'%tuple(100*np.mean(A[:,6]>m) for m in(2.2,2.5,2.8,3.)));print('tilt',pc(np.degrees(np.arccos(A[:,5])),'%.1f'),'e',pc(A[:,1]))
tt=np.r_[np.arange(2011.6,2029.1,.1)]-2017.5;e=dict(d);e['tv']=tt;V=[]
for a in A[::len(A)//600]:r=res(a,d,'dark',PR,full=True);V.append(model(a[:7],e,a[7])[1]+r[3]);
V=np.array(V);q=np.percentile(V,[16,50,84],0)
for Y in(2012.15,2027.1,2027.8,2028.2,2028.8):i=abs(tt+2017.5-Y).argmin();print('speed in %.1f: %.0f (68%% %.0f to %.0f)'%(Y,q[1,i],q[0,i],q[2,i]))
csv.writer(open('curve.csv','w')).writerows([('year','low','mid','high')]+[(round(a+2017.5,2),*np.round(b,2)) for a,b in zip(tt,q.T)])
csv.writer(open('speeds.csv','w')).writerows([('year','speed','error')]+[(round(a+2017.5,3),round(b,2),round(c,2)) for a,b,c in zip(d['tv'],d['v'],d['sv'])])
