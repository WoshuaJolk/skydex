"""Where the shadow falls: turns a shadow path in space into latitudes and longitudes."""
import datetime, warnings, numpy as np, erfa
warnings.filterwarnings('ignore'); A_,F=6378.137,1/298.257223563; B_=A_*(1-F); DT=69.2/86400     # TT - UT1, s (2027 value)
def cal(t,f='%Y-%m-%d %H:%M'): return (datetime.datetime(2000,1,1)+datetime.timedelta(days=t-DT-2451544.5)).strftime(f)
def c2t(jd): jd=np.atleast_1d(jd); z=0*jd; return erfa.c2t06a(jd,z,jd-DT,z,z,z)                     # sky axes -> Earth axes
def site(lat,lon):
    la,lo=np.radians(lat),np.radians(lon); n=A_/np.sqrt(1-F*(2-F)*np.sin(la)**2); return np.array([n*np.cos(la)*np.cos(lo),n*np.cos(la)*np.sin(lo),n*(1-F)**2*np.sin(la)]).T
def path(t,w,vw,s,sun,n=241,shift=None):
    """centre line. w, vw: shadow offset (km) and speed (km/day) at closest approach; s: star; sun: Sun; shift: km added to the offset"""
    w=np.array(w)+(0 if shift is None else shift); sp=np.linalg.norm(vw); b=np.linalg.norm(w); T=np.sqrt(max(0,(A_+300)**2-min(b,A_)**2))/sp; dt=np.linspace(-T,T,n); jd=t+dt
    M=c2t(jd); p=np.einsum('nij,nj->ni',M,w+np.outer(dt,vw)); sf=np.einsum('nij,j->ni',M,s); su=np.einsum('nij,j->ni',M,sun)
    k=np.array([1,1,A_/B_]); P,S=p*k,sf*k; a=(S**2).sum(1); b=(P*S).sum(1); c=(P**2).sum(1)-A_**2; D=b*b-a*c; lam=(-b+np.sqrt(np.where(D>0,D,np.nan)))/a
    g=p+lam[:,None]*sf; lon=np.degrees(np.arctan2(g[:,1],g[:,0])); up=g*np.array([1,1,(A_/B_)**2]); up/=np.linalg.norm(up,axis=1)[:,None]; an=lambda v:np.degrees(np.arcsin(np.clip((up*v).sum(1),-1,1)))
    return jd,np.degrees(np.arcsin(up[:,2])),lon,an(sf),an(su)
