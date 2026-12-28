"""Do smooth clocks explain the single TESS eclipses? Then what each three-star orbit predicts for 2027-28."""
from tri import *
import json,datetime as dt
L_=T.late_min.values;t=(T.t.values-2900)/1000;mn=(T.eclipse==1).values
for d in(1,2,3):
    c=0;o=[]
    for m in(mn,~mn):
        X=np.vander(t[m],d+1);w=1/T.et.values[m];b=np.linalg.lstsq(X*w[:,None],L_[m]*w,rcond=None)[0];z=(L_[m]-X@b)*w;c+=(z**2).sum();o.append(np.round((L_[m]-X@b)[(T.sector[m]==87).values],2))
    print('smooth clock, order',d,'each kind: chi2 %.0f for %d eclipses, %d numbers'%(c,len(T),2*(d+1)),o)
print('slope inside each sector, min per 25 days')
for s in(6,33,87,111):
    for e in(1,2):
        k=((T.sector==s)&(T.eclipse==e)).values;x=T.t.values[k];cf,cv=np.polyfit(x-x.mean(),L_[k],1,w=1/T.et.values[k],cov='unscaled');print(s,e,k.sum(),'%+.2f +- %.2f'%(cf[0]*25,cv[0,0]**.5*25))
P0=[(a['chi2'],np.array(a['p']),0) for a in json.load(open('solutions.json'))];P0=[(np.sum(res(p)**2),p) for v,p,s in P0];P0.sort(key=lambda a:a[0]);u=[]
for a in P0:
    if all(abs(np.log(a[1][7]/b[1][7]))>.02 for b in u):u.append(a)
date=lambda b:(dt.datetime(2014,12,8,12)+dt.timedelta(days=float(b))).strftime('%Y-%m-%d');out=[]
for v,p in u[:7]:
    d=dict(zip(N,p));n=2*np.pi/p[7];tp=TR-p[10]/n;ks=[tp+j*p[7] for j in range(-5,14)];pk=[x for x in ks if 3600<x<3760]+[x for x in ks if 4400<x<5200]
    tm,im,ts,is_=obs(p,t0=TR-10,t1=5150.,h=.03);e=lambda a,q:(a+Z-T0-P*(np.round((a+Z-T0)/P-q)+q))*1440
    g=np.arange(4380,5140,5.);D=np.interp(g,tm,e(tm-np.interp(im,TT,OM),0))-np.interp(g,ts,e(ts-np.interp(is_,TT,OS),PH2));a1=(p[6]/(3.87+p[6]))*(p[7]/365.25)**(2/3)*(3.87+p[6])**(1/3);e2=np.hypot(p[8],p[9]);K=29.785*a1*np.sin(p[11])/(p[7]/365.25)/np.sqrt(1-e2*e2)
    x=np.array([np.sin(p[4])*np.sin(p[12]),-np.sin(p[4])*np.cos(p[12]),np.cos(p[4])])@np.array([0,-np.sin(p[11]),np.cos(p[11])])
    print('chi2 %.0f P2 %.0f d mC %.2f e2 %.2f angle %.0f K %.1f km/s closest'%(v,p[7],p[6],e2,np.degrees(np.arccos(x)),K),[date(q) for q in pk],'main-second min',np.round(D[::15],1));out.append(dict(P=p[7],m=p[6],e=e2,chi=v,g=[(2014+(a+341.5)/365.25,float(b)) for a,b in zip(g,D)]))
json.dump(out,open('pred.json','w'))
