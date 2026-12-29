"""Heliocentric and barycentric ecliptic J2000 elements for the viewer."""
from finB import *
def el(o,p,helio=True):
    x,v=o.state(p); mu=GMS if helio else SM
    if helio: x=x-EPH['sun'](T0); v=v-EPH['sun'](T0,1)
    e_=np.radians(23.4392911); R=np.array([[1,0,0],[0,np.cos(e_),np.sin(e_)],[0,-np.sin(e_),np.cos(e_)]]); x=R@x; v=R@v; r=np.linalg.norm(x); a=1/(2/r-v@v/mu); h=np.cross(x,v); ev=np.cross(v,h)/mu-x/r; e=np.linalg.norm(ev); inc=np.arccos(h[2]/np.linalg.norm(h)); n=np.array([-h[1],h[0],0]); n/=np.linalg.norm(n); O=np.arctan2(n[1],n[0]); w=np.arctan2(np.cross(n,ev)@h/np.linalg.norm(h),n@ev); E=np.arctan2(x@v/np.sqrt(mu*a),1-r/a); Mn=E-e*np.sin(E); d=lambda q:float(np.degrees(q)%360)
    return dict(a=a,e=e,i=d(inc),node=d(O),peri=d(w),M0=d(Mn),n=float(np.degrees(np.sqrt(mu/a**3))),epoch=T0+2400000.5,q=a*(1-e),r=r,years_from_perihelion=float(((np.degrees(Mn)+180)%360-180)/np.degrees(np.sqrt(mu/a**3))/365.25))
if __name__=='__main__':
    for i,f in(('R1400-S140','froz_R1400-S140'),('R1400-S068','froz_R1400-S068'),('R1400-S117','froz_R1400-S117'),('R1400-S067','final_all_S067')):
        o=objB(i); p=pickle.load(open(f+'.pkl','rb'))[0]; print(i,{k:round(v,4) for k,v in el(o,p).items()})
