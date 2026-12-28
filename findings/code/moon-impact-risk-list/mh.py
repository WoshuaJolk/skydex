import numpy as np, ctypes as C, json, os
import subprocess, sys
D=os.path.dirname(os.path.abspath(__file__)); LIB=D+('/libmoon.dylib' if sys.platform=='darwin' else '/libmoon.so')
if not os.path.exists(D+'/eph.bin'): subprocess.run([sys.executable,'export_eph.py'],cwd=D,check=True,stdout=subprocess.DEVNULL)   # planets from DE440, once
if not os.path.exists(LIB): subprocess.run(['cc','-O3','-ffast-math','-fno-finite-math-only','-march=native','-shared','-fPIC','-pthread','-o',LIB,D+'/moonhit.c','-lm'],check=True)
lib=C.CDLL(LIB); assert lib.init(D.encode())==0
REC=np.dtype([('clone','i4'),('body','i4'),('t','f8'),('r','f8',3),('v','f8',3),('dmin','f8')])
P=C.c_void_p; lib.run.restype=C.c_long
lib.run.argtypes=[C.c_int,P,P,P,C.c_double,C.c_double,C.c_double,C.c_double,C.c_int,P,C.c_long,P]
lib.sunpv.argtypes=[C.c_double,P]; lib.bodies.argtypes=[C.c_int,C.c_double,P]
AU=149597870.7; RE,RM=6378.1363,1737.4; LD=384400.; GMS=132712440041.279419*86400.**2
eps=np.radians(84381.448/3600); ROT=np.array([[1,0,0],[0,np.cos(eps),-np.sin(eps)],[0,np.sin(eps),np.cos(eps)]])
def jd(y,m=1,d=1.0):
    import datetime; return (datetime.date(y,m,1)-datetime.date(2000,1,1)).days+2451544.5+(d-1)
def cal(t):
    import datetime; x=datetime.datetime(2000,1,1)+datetime.timedelta(days=t-2451544.5); return x.strftime('%Y-%m-%d %H:%M')
def sun(t):
    o=np.zeros(6); lib.sunpv(t,o.ctypes.data); return o
def body(b,t):
    o=np.zeros(6); lib.bodies(b,t,o.ctypes.data); return o
def run(s,t0,A=None,tstart=jd(2027),t1=jd(2101),thr=0.1*AU,eps=1e-7,nth=6,cap=None):
    s=np.ascontiguousarray(np.atleast_2d(s),'f8'); n=len(s); t0=np.ascontiguousarray(np.broadcast_to(t0,n),'f8')
    A=np.zeros((n,3)) if A is None else np.ascontiguousarray(np.broadcast_to(A,(n,3)),'f8')
    cap=cap or max(20000,n*400); out=np.zeros(cap,REC)
    k=lib.run(n,s.ctypes.data,t0.ctypes.data,A.ctypes.data,tstart,t1,thr,eps,nth,out.ctypes.data,cap,None)
    assert k<=cap,('records overflow',k,cap); return out[:k]
def goto(s,t0,A,t1,nth=1,eps=1e-7):
    s=np.ascontiguousarray(np.atleast_2d(s),'f8'); n=len(s); t0=np.ascontiguousarray(np.broadcast_to(t0,n),'f8'); A=np.ascontiguousarray(np.broadcast_to(A,(n,3)),'f8')
    out=np.zeros((n,6)); r=np.zeros(8,REC); lib.run(n,s.ctypes.data,t0.ctypes.data,A.ctypes.data,1e9,t1,1.0,eps,nth,r.ctypes.data,8,out.ctypes.data); return out
def el2state(el,t):
    # el: e,q[au],tp,node,peri,i [deg]; vectorised, heliocentric ecliptic -> barycentric ICRF km, km/day
    e,q,tp,om,w,i=np.atleast_2d(el).T; a=q*AU/(1-e); n=np.sqrt(GMS/a**3); M=n*(t-tp); M=(M+np.pi)%(2*np.pi)-np.pi
    E=np.where(e<.8,M,np.pi*np.sign(M))
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    x=a*(np.cos(E)-e); y=a*np.sqrt(1-e*e)*np.sin(E); r=a*(1-e*np.cos(E)); vx=-a*a*n/r*np.sin(E); vy=a*a*n/r*np.sqrt(1-e*e)*np.cos(E)
    om,w,i=np.radians(om),np.radians(w),np.radians(i); co,so,cw,sw,ci,si=np.cos(om),np.sin(om),np.cos(w),np.sin(w),np.cos(i),np.sin(i)
    PP=np.array([co*cw-so*sw*ci,so*cw+co*sw*ci,sw*si]); QQ=np.array([-co*sw-so*cw*ci,-so*sw+co*cw*ci,cw*si])
    X=ROT@(PP*x+QQ*y); V=ROT@(PP*vx+QQ*vy); return np.vstack([X,V]).T+sun(t)
class Obj:
    def __init__(s,o):
        s.des=o['des']; s.o=o; c=o['cov']; same='elements' not in c; s.t0=float(c.get('epoch') or o['epoch']); v={e['name']:float(e['value']) for e in c['elements']} if not same else {k:float(x) for k,x in o['elements'].items()}
        lab=c['labels']; s.lab=lab; nm={'node':'om','peri':'w'}
        mp={m['name']:m for m in (o.get('model_pars') or [])}; vals=[]
        for l in lab:
            k=nm.get(l,l); vals.append(v[k] if k in v else float(mp[k]['value']))
        s.x0=np.array(vals); s.C=np.array(c['data'],float); s.C=(s.C+s.C.T)/2
        s.A=np.array([float(mp[k]['value']) if k in mp else 0. for k in ('A1','A2','A3')]); s.iA=[lab.index(k) if k in lab else None for k in ('A1','A2','A3')]
        e,q=s.x0[0],s.x0[1]; s.e,s.q=e,q
        # weak direction: gradient of mean anomaly at t_ref
        self=s
    def grad(s,tref):
        g=np.zeros(len(s.x0)); e,q,tp=s.x0[:3]; f=lambda e,q,tp: np.sqrt(GMS/(q*AU/(1-e))**3)*(tref-tp)
        for k,h in ((0,1e-6),(1,1e-6),(2,1e-3)):
            a=[e,q,tp]; b=[e,q,tp]; a[k]+=h; b[k]-=h; g[k]=(f(*a)-f(*b))/(2*h)
        if s.iA[1] is not None:   # A2 drifts a: da/dt ~ 2 A2 n/(...) ; effect on M ~ -(3/4) n/a * adot *T^2
            aa=q/(1-e); n=np.sqrt(2.959122082841196e-4/aa**3); T=tref-s.t0; adot=2/(n*(1-e*e)*aa**2); g[s.iA[1]]=-0.75*n/aa*adot*T*T
        return g
    def split(s,tref):
        g=s.grad(tref); Cg=s.C@g; v=g@Cg; s.dir=Cg/np.sqrt(v); s.sigM=np.sqrt(v)
        R=s.C-np.outer(Cg,Cg)/v; sc=np.sqrt(np.maximum(np.diag(s.C),1e-300)); w,U=np.linalg.eigh(R/np.outer(sc,sc)); s.res=(sc[:,None]*U)*np.sqrt(np.maximum(w,0)); return s
    def states(s,z,resid=False,rng=None):
        z=np.atleast_1d(z); X=s.x0+z[:,None]*s.dir
        if resid: X=X+(rng.standard_normal((len(z),len(s.x0)))@s.res.T)
        A=np.tile(s.A,(len(z),1))
        for k in (0,1,2):
            if s.iA[k] is not None: A[:,k]=X[:,s.iA[k]]
        return el2state(X[:,:6],s.t0),A
def load():
    out={}
    for l in open(D+('/orbits.jsonl' if os.path.exists(D+'/orbits.jsonl') else '/orbits_listed.jsonl')):
        try:o=json.loads(l)
        except Exception: continue
        if o.get('cov') and o['cov'].get('data'): out[o['des']]=o
    return out
