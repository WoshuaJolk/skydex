"""Directions of dust released at rest from four asteroids (syndynes), seen from Earth."""
import urllib.request,urllib.parse,numpy as np
def vec(c,cmd,times):
    q=dict(format='text',COMMAND=f"'{cmd}'",EPHEM_TYPE='VECTORS',CENTER=f"'{c}'",TLIST=' '.join('%.3f'%t for t in times),OUT_UNITS="'AU-D'",REF_PLANE="'FRAME'",VEC_TABLE="'2'",CSV_FORMAT='YES')
    t=urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(q),timeout=40).read().decode(); return np.array([[float(v) for v in l.split(',')[2:8]] for l in t.split('$$SOE')[1].split('$$EOE')[0].strip().split('\n')])
GM=2.9591220828559e-4
def prop(s,mu,T,n=400):
    h=T/n; f=lambda y:np.r_[y[3:],-mu*y[:3]/np.linalg.norm(y[:3])**3]; y=s.copy()
    for _ in range(n): a=f(y);b=f(y+h/2*a);c=f(y+h/2*b);d=f(y+h*c); y=y+h/6*(a+2*b+2*c+d)
    return y
def away(c,e):
    f=lambda p:(np.arctan2((p-e[:3])[1],(p-e[:3])[0]),np.arcsin((p-e[:3])[2]/np.linalg.norm(p-e[:3]))); a,b=f(c[:3]),f(c[:3]*1.0005); return np.degrees(np.arctan2((b[0]-a[0])*np.cos(a[1]),b[1]-a[1]))%360
if __name__=='__main__':
    ag=[15,30,60,100,150,200]
    for o,t0 in(('2022 AB8',2459638.74),('2017 EM4',2457841.8),('2017 EM4',2457896.75),('2010 CA54',2460812.),('2020 SO28',2459245.)):
        S=vec('@10',f'DES={o};',[t0-a for a in reversed(ag)]+[t0]); e=vec('@10','399',[t0])[0]; c=S[-1]; print(o,'JD',t0,'away from the Sun: PA%.0f'%away(c,e))
        def sky(p): d=p-e[:3]; return np.arctan2(d[1],d[0]),np.arcsin(d[2]/np.linalg.norm(d))
        r0,d0=sky(c[:3])
        for b in(.1,.01,.001):
            o=[]
            for a,s in zip(reversed(ag),S): p=prop(s,GM*(1-b),a); q=prop(s,GM,a); r,d=sky(c[:3]+p[:3]-q[:3]); x=(r-r0)*np.cos(d0);y=d-d0; o.append('%dd: PA%.0f %.1f"'%(a,np.degrees(np.arctan2(x,y))%360,np.hypot(x,y)*206265))
            print('  beta',b,' '.join(o))
