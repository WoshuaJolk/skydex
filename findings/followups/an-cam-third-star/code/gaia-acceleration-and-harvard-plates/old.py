"""Old eclipse times, eclipse geometry over the centuries, forecast in UTC, Harvard plates."""
from an import *;import json,multiprocessing as mp
from astropy.time import Time;from astropy.coordinates import SkyCoord,EarthLocation
R=json.load(open('runs.json'));b=np.array(next(x for n,c,x,o in R if n=='all'));Q=[np.array(x) for n,c,x,o in R if n=='noise all' and c<60];RS=215.032;h=.05
S=SkyCoord(61.49032,76.88665,unit='deg');EL=EarthLocation.from_geodetic(10,50)
def utc(j):
    t=Time(j,format='jd',scale='tdb')
    for _ in range(3):u=Time(j,format='jd',scale='tdb')-t.light_travel_time(S,location=EL);t=u
    return u.utc.iso[:19]
def ecl(q,lo,hi):
    P=q[0];n=np.arange(int(lo/P)-1,int(hi/P)+2);p=par(q);out=[]
    for k,t0 in((0,TT[K0==0][1]),(1,TT[K0==1][3])):
        t=t0+n*P
        t=np.clip(t,lo-60,hi+60)
        for _ in range(12):t=line(traj(p,t,h),t)
        o=traj(p,t,h);v=np.hypot(o[:,3],o[:,4]);out.append((t,(o[:,0]*o[:,4]-o[:,1]*o[:,3])/v*RS,np.arccos(np.clip(np.abs((o[:,0]*o[:,4]-o[:,1]*o[:,3]))*0,0,1)),o[:,2]<0))
    return out
OLD=[(2426003.47,0,'Strohmeier 1960'),(2445023.32,1,'Brelstaff 1982'),(2445674.23,1,'Brelstaff 1982'),(2451532.683,1,'Kim 2018'),(2451537.605,0,'Kim 2018'),(2454955.6932,1,'Samolyk 2010'),(2455590.2891,0,'Hubscher 2011'),(2455627.6431,1,'Hubscher 2012'),(2456887.5481,1,'Hubscher 2015')]
def f(q):
    e=ecl(q,-33500,1500);r=[]
    for t,k,_ in OLD:x=e[k][0];i=abs(x-(t-T0)).argmin();r.append((t-T0-x[i])*1440)
    return r
def far(q):
    e=ecl(q,-60000,60000);return e
if __name__=='__main__':
    t0=time.time()
    with mp.Pool(10) as po:F=np.array(po.map(f,[b]+Q[:19]));G=po.map(far,[b]+Q[:9])
    print('old times, seen minus forecast (min)');[print(' ',n,'%.1f'%yr(t-T0),'main' if k==0 else 'second',F[0,i].round(0),'spread of refits',F[1:,i].std().round(0)) for i,(t,k,n) in enumerate(OLD)]
    print('radii 2.159+2.646=4.805; distance of centres at mid-eclipse (solar radii)')
    for y in range(1860,2181,20):
        print(' ',y,*['%s %.2f +- %.2f;'%(('main','second')[k],np.mean(v:=[np.interp((y-yr(0))*365.25,g[k][0],g[k][1]) for g in G]),np.std(v)) for k in(0,1)])
    for n,j in zip(('main','second','main','second'),range(4)):
        v=[o['fc'][j] for nn,c,x,o in R if nn=='noise all' and c<60];print(n,'BJD %.4f = %s UTC +- %.1f min'%(np.mean(v),utc(np.mean(v)),np.std(v)*1440))
    p=par(b);print('third star: mass %.2f, period %.2f yr, e %.2f, orbit %.1f au = %.0f mas, nearest to the pair in %.1f and %.1f; tilt between orbits %.0f deg'%(p[2],p[9]/365.25,p[10],(a_:=(sum(p[:3])*(p[9]/365.25)**2)**(1/3)),a_*PLX,yr(p[14]),yr(p[14]+p[9]),next(o for n,c,x,o in R if n=='all')['mut']))
    print(round(time.time()-t0))
