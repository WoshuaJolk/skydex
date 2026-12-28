"""Blind test: each fitted three-star orbit against times and tilts it never saw (1999-2017)."""
from tri import *
import json
O=pd.read_csv('tj/eclipse_times.csv');O=O[~O.source.str.contains('TESS')];D=pd.read_csv('tj/tilt_per_dataset.csv')
R=[(a['chi2'],np.array(a['p']),0) for a in json.load(open('solutions.json'))];R.sort(key=lambda a:a[0]);u=[]
for a in R:
    if all(abs(np.log(a[1][7]/b[1][7]))>.004 or abs(a[1][11]-b[1][11])>.15 for b in u):u.append(a)
n=len(T);rows=[]
for v,p,s in u[:9]:
    r=res(p,1,True);tm,im,ts,is_=obs(p,t0=-6000.,t1=4600.,h=.03)
    tm2=tm-np.interp(im,TT,OM);ts2=ts-np.interp(is_,TT,OS);o=[]
    for x in O.itertuples():
        a=tm2 if x.eclipse=='main' else ts2;t=x.mjd-Z;j=np.argmin(abs(a-t));o.append((t-a[j])*1440)
    o=np.array(o);e=O.error_days.values*1440
    tl=[np.interp((y-2014)*365.25-341.5,tm,90-im) for y in(1999.9,2001.5,2003.6,2005.7,2008,2015.8,2024.98,2030,2040)] if True else 0
    print('P2 %.1f mC %.2f e2 %.2f i1 %.1f i2 %.1f dOm %.0f | total %.0f time %.0f tilt %.0f group %.0f asas %.0f'%(p[7],p[6],np.hypot(p[8],p[9]),*np.degrees([p[4],p[11],p[12]]),v,(r[:n]**2).sum(),(r[n:2*n]**2).sum(),(r[2*n:2*n+NG]**2).sum(),(r[2*n+NG:-3]**2).sum()))
    print('   old times, min late:',' '.join('%.0f'%x for x in o),'| chi2 %.0f'%((o/np.hypot(e,.5))**2).sum());print('   tilt 1999.9..2003.6,05.7,08,15.8,24.98,30,40:',np.round(tl,2))
print('errors',np.round(e,1),len(A))
