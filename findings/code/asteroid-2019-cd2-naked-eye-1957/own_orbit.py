"""Independent check: 2019 CD2 flown back from its 2026 orbit to 1957 with our own code (Sun, planets, Moon from DE440, relativity, Earth's flattening)."""
import json,urllib.request,numpy as np,naif_de440,time; from jplephem.spk import SPK; from scipy.integrate import solve_ivp; from scipy.optimize import minimize_scalar
k=SPK.open(naif_de440.de440); GM={10:132712440041.279419,1:22031.868551,2:324858.592,4:42828.375816,5:126712764.1,6:37940584.8418,7:5794556.4,8:6836527.10058,399:398600.435507,301:4902.800118}; D=86400.; CL=299792.458*D; AU=149597870.7
def pos(t):
    e=k[0,3].compute(t); P={b:k[0,b].compute(t) for b in (10,1,2,4,5,6,7,8)}; P[399]=e+k[3,399].compute(t); P[301]=e+k[3,301].compute(t); return P
def f(t,y):
    P=pos(t); x,v=y[:3],y[3:]; a=np.zeros(3)
    for b,g in GM.items(): d=P[b]-x; r=np.linalg.norm(d); a+=g*D*D*d/r**3
    s,sv=k[0,10].compute_and_differentiate(t); r=x-s; w=v-sv; R=np.linalg.norm(r); g=GM[10]*D*D; a+=g/(CL*CL*R**3)*((4*g/R-w@w)*r+4*(r@w)*w)
    d=x-P[399]; R=np.linalg.norm(d)
    if R<2e6: z=5*(d[2]/R)**2; q=1.5*1.08262545e-3*GM[399]*D*D*6378.1363**2/R**5; a-=q*d*np.array([1-z,1-z,3-z])
    return np.r_[v,a]
o=json.load(urllib.request.urlopen('https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2019%20CD2&full-prec=true',timeout=40))['orbit']; el={x['name']:float(x['value']) for x in o['elements']}; t0=float(o['epoch']); e=el['e']; a=el['a']*AU; g=GM[10]*D*D; n=np.sqrt(g/a**3); M=np.radians(el['ma']); E=M
for _ in range(50): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
r=a*(1-e*np.cos(E)); X=np.array([a*(np.cos(E)-e),a*np.sqrt(1-e*e)*np.sin(E),0]); V=np.array([-a*a*n/r*np.sin(E),a*a*n/r*np.sqrt(1-e*e)*np.cos(E),0]); c,s=np.cos,np.sin; O,w,i,q=[np.radians(z) for z in (el['om'],el['w'],el['i'],84381.448/3600)]
Rz=lambda t:np.array([[c(t),-s(t),0],[s(t),c(t),0],[0,0,1]]); Rx=lambda t:np.array([[1,0,0],[0,c(t),-s(t)],[0,s(t),c(t)]]); Q=Rx(q)@Rz(O)@Rx(i)@Rz(w); sp,sv=k[0,10].compute_and_differentiate(t0); T=time.time()
z=solve_ivp(f,(t0,2435869.0),np.r_[Q@X+sp,Q@V+sv],method='DOP853',rtol=1e-12,atol=[1e-3]*3+[1e-6]*3,dense_output=True); h=lambda t:np.linalg.norm(z.sol(t)[:3]-pos(t)[399]); m=minimize_scalar(h,bounds=(2435870.0+.0,2435871.5),method='bounded',options=dict(xatol=1e-8)); print('epoch',t0,'closest %.0f km at JD %.5f TDB'%(m.fun,m.x),'| JPL 0.000503 au = %.0f km'%(0.000503*AU),'steps',len(z.t),'%.0f s'%(time.time()-T))
