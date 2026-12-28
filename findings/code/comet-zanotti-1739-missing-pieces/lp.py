# one-revolution dust trails of long-period comets: where does the dust ring cross Earth's path, year by year?
import sys,time,warnings; warnings.filterwarnings('ignore'); from mh import *
import rebound,assist,naif_de440
EPH=assist.Ephem(naif_de440.de440); DUR=C.c_double.in_dll(lib,'DUR')
MUB=(132712440041.279419+22031.868551+324858.592+4902.800118+398600.435507+42828.375816+126712764.1+37940584.8418+5794556.4+6836527.10058)*86400.**2  # km3/day2, whole Solar System
def comets(): return {json.loads(l)['des'].split('/')[-1]:json.loads(l) for l in open('comets.jsonl')}
def nominal(o):
    el=o['elements']; x=[[float(el[k]) for k in ('e','q','tp','om','w','i')]]; return float(o['epoch']),np.array(x)
def h2s(x,t):   # heliocentric ecliptic elements -> barycentric state, any eccentricity
    e,q,tp,om,w,i=x; q=q*AU; mu=GMS; dt=t-tp
    # universal: solve true anomaly by Kepler (elliptic/hyperbolic) in terms of q,e
    from scipy.optimize import brentq
    if e<1: a=q/(1-e); n=np.sqrt(mu/a**3); M=n*dt; M=(M+np.pi)%(2*np.pi)-np.pi; f=lambda E:E-e*np.sin(E)-M; E=brentq(f,-np.pi-1,np.pi+1,xtol=1e-15); nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
    elif e==1: Wm=3*np.sqrt(mu/(2*q**3))*dt; y=np.cbrt(Wm/2+np.sqrt(Wm*Wm/4+1)); nu=2*np.arctan(y-1/y)
    else: a=q/(e-1); n=np.sqrt(mu/a**3); M=n*dt; f=lambda H:e*np.sinh(H)-H-M; H=brentq(f,-20,20,xtol=1e-15); nu=2*np.arctan(np.sqrt((e+1)/(e-1))*np.tanh(H/2))
    p=q*(1+e); r=p/(1+e*np.cos(nu)); s=np.sqrt(mu/p); om,w,i=np.radians([om,w,i]); co,so,cw,sw,ci,si=np.cos(om),np.sin(om),np.cos(w),np.sin(w),np.cos(i),np.sin(i)
    P_=ROT@np.array([co*cw-so*sw*ci,so*cw+co*sw*ci,sw*si]); Q_=ROT@np.array([-co*sw-so*cw*ci,-so*sw+co*cw*ci,cw*si])
    return np.r_[r*(np.cos(nu)*P_+np.sin(nu)*Q_),s*(-np.sin(nu)*P_+(e+np.cos(nu))*Q_)]+sun(t)
def back(s,t0,t1):  # ASSIST, both directions, gravity only
    sim=rebound.Simulation(); ex=assist.Extras(sim,EPH); ex.forces=['SUN','PLANETS','GR_EIH']; sim.t=t0-EPH.jd_ref; p=s/AU; sim.add(x=p[0],y=p[1],z=p[2],vx=p[3],vy=p[4],vz=p[5]); sim.integrate(t1-EPH.jd_ref); q=sim.particles[0]; return np.r_[q.xyz,q.vxyz]*AU
def bel(s,t):    # barycentric elements: q, 1/a, unit vectors, perihelion time
    r,v=s[:3],s[3:]; R=np.linalg.norm(r); ia=2/R-v@v/MUB; h=np.cross(r,v); ev=np.cross(v,h)/MUB-r/R; e=np.linalg.norm(ev); P_=ev/e; W=h/np.linalg.norm(h); Q_=np.cross(W,P_); q=(h@h)/MUB/(1+e)
    return dict(q=q,ia=ia,e=e,P=P_,Q=Q_,tp=t+tperi(q,e,-R))
def tperi(q,e,R):   # days from inbound distance |R| to perihelion
    R=abs(R); p=q*(1+e)
    if abs(e-1)<1e-9:
        y=np.sqrt(R/q-1); return np.sqrt(2*q**3/MUB)*(y+y**3/3)
    a=q/(1-e); 
    if e<1: E=np.arccos(np.clip((1-R/a)/e,-1,1)); return np.sqrt(a**3/MUB)*(E-e*np.sin(E))
    H=np.arccosh((1-R/a)/e); return np.sqrt(-a**3/MUB)*(e*np.sinh(H)-H)
def start(b,ia,tp,lead,R=None):   # inbound state on the same path with another energy; arrays ok
    ia=np.atleast_1d(ia); tp=np.broadcast_to(tp,ia.shape); S=np.zeros((len(ia),6)); T=np.zeros(len(ia)); q=b['q']
    for k,(x,t) in enumerate(zip(ia,tp)):
        e=1-q*x; Rk=R if x<=0 else min(R,(1+e)/x*.999); p=q*(1+e); c=(p/Rk-1)/e; nu=-np.arccos(np.clip(c,-1,1)); s=np.sqrt(MUB/p)
        S[k]=np.r_[Rk*(np.cos(nu)*b['P']+np.sin(nu)*b['Q']),s*(-np.sin(nu)*b['P']+(e+np.cos(nu))*b['Q'])]; T[k]=t-tperi(q,e,Rk)
    return S,T
def original(o,Rst=60*AU,x=None):
    t0,x0=nominal(o); s=h2s(x0[0] if x is None else x,t0); t=t0-300
    b=bel(s,t0)
    while True:
        b0=back(s,t0,t)
        if (np.linalg.norm(b0[:3])>Rst and b0[:3]@b0[3:]<0) or t<jd(1725): break
        t-=1500
    return bel(b0,t),np.linalg.norm(b0[:3]),t
def trail(b,R,y0,y1,half=20,step=.5,thr=.06,comet_tp=None,ref=None):
    """dust that left with the comet one orbit earlier, arriving between years y0 and y1; returns closest Earth passes of the dust line"""
    if b['ia']<=0: return None
    P0=2*np.pi/np.sqrt(MUB)*b['ia']**-1.5; doy=ref; tps=[]
    for y in range(y0,y1+1):
        c=jd(y)+doy; tps+=list(np.arange(c-half,c+half+1e-9,step))
    tps=np.array(tps); ia=(2*np.pi/np.sqrt(MUB)/np.maximum(P0+tps-b['tp'],.2*P0))**(2/3); S,T=start(b,ia,tps,None,R); DUR.value=400.; 
    if (T<jd(1701)).any(): raise ValueError('starts before tables')
    # DUR counts from start: use lead + 250 days
    out=[]; DUR.value=float((tps-T).max()+250)
    r=run(S,T,None,tstart=jd(y0)-200,t1=jd(y1+1),thr=thr*AU,nth=8,cap=len(S)*6+1000); return tps,S,T,r
def passes(tps,r,gap=60.):
    """join neighbouring dust grains into a line and find its closest point to Earth for each crossing"""
    r=np.sort(r,order=['clone','t']); by={}
    for x in r: by.setdefault(int(x['clone']),[]).append(x)
    seg=[]
    for i in by:
        if i+1 not in by or tps[i+1]-tps[i]>5: continue
        for p in by[i]:
            c=[q for q in by[i+1] if abs(q['t']-p['t'])<5]
            if not c: continue
            q=min(c,key=lambda q:abs(q['t']-p['t'])); d=q['r']-p['r']; L=d@d; u=np.clip(-(p['r']@d)/L,0,1) if L>0 else 0; m=p['r']+u*d; seg.append((np.linalg.norm(m)/AU,p['t']+u*(q['t']-p['t']),tps[i]+u*(tps[i+1]-tps[i]),np.linalg.norm(p['v'])/86400,m,p['v']))
    seg.sort(key=lambda s:s[1]); out=[]
    for s in seg:
        if out and s[1]-out[-1][1]<gap:
            if s[0]<out[-1][0]: out[-1]=s
        else: out.append(s)
    return out
def signed(t,m):   # + when the dust line passes outside Earth's path (r_D - r_E, approximately)
    e=body(5,t)[:3]-sun(t)[:3]; return np.sign(m@e)
