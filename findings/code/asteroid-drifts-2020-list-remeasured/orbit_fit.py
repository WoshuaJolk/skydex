"""Orbit plus transverse-drift fit from Minor Planet Center optical data.
Own code: 8th-order Runge-Kutta, Sun + planets + Moon + Pluto (DE440s), ten large asteroids (Horizons splines),
solar 1PN term, a_t = A2 (1 au/r)^2, star-catalogue debiasing (Eggl et al. 2020), station weights after Veres et al. 2017.
usage: orbit_fit.py SCRATCH id ...      (SCRATCH holds obs/, deb/, de440s.bsp, obscodes.html)
"""
import numpy as np,json,sys,re,os,urllib.request,urllib.parse,warnings;warnings.filterwarnings('ignore')
import numba as nb,erfa
from jplephem.spk import SPK
from scipy.interpolate import CubicSpline
from scipy.integrate._ivp import dop853_coefficients as dc
from astropy_healpix import HEALPix
from astropy.time import Time
from astropy.utils import iers;iers.conf.auto_download=False;iers.conf.iers_degraded_accuracy='ignore'
import astropy.units as u
X=sys.argv[1] if len(sys.argv)>1 else '.';AU=149597870.7;C=299792.458*86400/AU;OBL=None
G=np.array([132712440041.279419,22031.868551,324858.592,398600.435507,4902.800118,42828.375816,126712764.1,37940584.8418,5794556.4,6836527.10058,975.5])*(86400**2/AU**3)
AST={'1':62.6289,'2':13.6659,'3':1.9206,'4':17.2882,'10':5.6251,'704':2.5919,'511':3.8945,'52':2.6830,'15':2.0236,'16':1.5897}
NS=dc.N_STAGES;A_=np.array(dc.A[:NS,:NS]);B_=np.array(dc.B);C_=np.array(dc.C[:NS])
def hz(cmd,**k):
    p=dict(format='text',COMMAND=f"'{cmd}'",EPHEM_TYPE="'VECTORS'",CENTER="'500@0'",REF_PLANE="'FRAME'",OUT_UNITS="'AU-D'",VEC_TABLE="'2'",CSV_FORMAT="'YES'",OBJ_DATA="'NO'",**k)
    for i in range(3):
        try: t=urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(p),timeout=60).read().decode();return np.array([[float(x) for j,x in enumerate(l.split(',')) if j!=1 and x.strip()] for l in t.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()])
        except Exception as e: err=e
    raise err
def asts():
    f=X+'/ast.npz'
    if not os.path.exists(f): np.savez(f,**{'a'+k:hz(k+';',START_TIME="'1945-01-01'",STOP_TIME="'2027-02-01'",STEP_SIZE="'10d'")[:,:4] for k in AST})
    z=np.load(f);return [(CubicSpline(z['a'+k][:,0],z['a'+k][:,1:]),AST[k]*86400**2/AU**3) for k in AST]
class Eph:
    def __init__(s): s.k=SPK.open(X+'/de440s.bsp');s.a=asts();s.gm=np.r_[G,[g for _,g in s.a]]
    def pos(s,t,earth=False):
        k=s.k;p=lambda a,b:k[a,b].compute(t);E=p(0,3)+p(3,399)
        if earth: return (E/AU).T
        L=[p(0,10),p(0,1),p(0,2),E,p(0,3)+p(3,301)]+[p(0,j) for j in(4,5,6,7,8,9)]
        return np.concatenate([np.array(L).transpose(2,0,1)/AU,np.array([f(t) for f,_ in s.a]).transpose(1,0,2)],1)
    def sunv(s,t): return (s.k[0,10].compute_and_differentiate(t)[1]/AU).T
@nb.njit(fastmath=True,cache=True)
def acc(y,P,vs,gm,A2,o):
    ax=ay=az=0.
    for j in range(len(gm)):
        dx=P[j,0]-y[0];dy=P[j,1]-y[1];dz=P[j,2]-y[2];r2=dx*dx+dy*dy+dz*dz;q=gm[j]/(r2*np.sqrt(r2));ax+=q*dx;ay+=q*dy;az+=q*dz
    x=y[0]-P[0,0];yy=y[1]-P[0,1];z=y[2]-P[0,2];u_=y[3]-vs[0];v=y[4]-vs[1];w=y[5]-vs[2];r=np.sqrt(x*x+yy*yy+z*z)
    rv=x*u_+yy*v+z*w;v2=u_*u_+v*v+w*w;k=gm[0]/(299792.458*86400/149597870.7)**2/r**3;a=4*gm[0]/r-v2;b=4*rv
    tx=u_-rv*x/r**2;ty=v-rv*yy/r**2;tz=w-rv*z/r**2;tn=np.sqrt(tx*tx+ty*ty+tz*tz);f=A2/r**2/tn
    o[0]=y[3];o[1]=y[4];o[2]=y[5];o[3]=ax+k*(a*x+b*u_)+f*tx;o[4]=ay+k*(a*yy+b*v)+f*ty;o[5]=az+k*(a*z+b*w)+f*tz
@nb.njit(cache=True)
def integ(y0,h,P,V,gm,A2,A,B):
    n=len(h);S=len(B);Y=np.empty((n+1,6));F=np.empty((n+1,6));y=y0.copy();K=np.zeros((S,6));Y[0]=y
    for i in range(n):
        for s in range(S):
            t=y.copy()
            for j in range(s):
                if A[s,j]!=0:
                    for c in range(6): t[c]+=h[i]*A[s,j]*K[j,c]
            acc(t,P[i,s],V[i,s],gm,A2,K[s])
        F[i]=K[0]
        for s in range(S):
            for c in range(6): y[c]+=h[i]*B[s]*K[s,c]
        Y[i+1]=y
    acc(y,P[n-1,S-1],V[n-1,S-1],gm,A2,F[n]);return Y,F
def grid(E,y0,t0,t1):
    # steps from a coarse pass: small near the Sun and near planets
    t=t0;y=y0.copy();H=[];s=np.sign(t1-t0);o=np.zeros(6)
    while (t1-t)*s>1e-9:
        P=E.pos(np.array([t]))[0];d=np.linalg.norm(P[:11]-y[:3],axis=1);h=min(2.,2.2*d[0]**1.5,*(max(.02,60*d[j]*(1 if j>5 else .7)) for j in range(1,11)))
        h=s*min(h,abs(t1-t));T=t+h*C_;PP=E.pos(T)[None];VV=E.sunv(T)[None];y=integ(y,np.array([h]),PP,VV,E.gm,0.,A_,B_)[0][-1];H.append(h);t+=h
    return np.array(H)
CAT=dict(zip('a b c d e g i j l m n o p q r t u v w L N Q R S U Y'.split(),range(26)))
MAP={'USNOA1':'a','USNOSA1':'b','USNOA2':'c','USNOSA2':'d','UCAC1':'e','Tyc2':'g','GSC1.1':'i','GSC1.2':'j','GSC':'i','ACT':'l','GSCACT':'m','SDSS8':'n','USNOB1':'o','PPM':'p','UCAC4':'q','UCAC2':'r','PPMXL':'t','UCAC3':'u','NOMAD':'v','CMC14':'w','2MASS':'L','SDSS7':'N','CMC15':'Q','SSTRC4':'R','URAT1':'S','UCAC5':'Y'}
W={'703':.9,'691':.6,'644':.5,'704':1.,'G96':.5,'F51':.2,'F52':.2,'G45':.6,'699':.8,'D29':.75,'C51':1.,'E12':.75,'608':.6,'J75':1.,'568':.3,'T05':.8,'T08':.8,'T09':.3,'T12':.3,'W84':.3,'M22':.8,'W68':.8,'V06':.6,'I52':.5,'H01':.4,'673':.4,'645':.3,'689':.5,'950':.5,'C57':1.5,'X05':.2,'W94':.4,'W93':.4,'K91':.4,'K92':.4,'K93':.4,'W85':.4,'W86':.4,'W87':.4,'V37':.4,'Q63':.4,'Q64':.4,'Z21':.4,'Z31':.4,'Z24':.4,'V39':.4,'V38':.4}
def codes():
    d={}
    for l in open(X+'/obscodes.html',encoding='latin1'):
        try: d[l[:3]]=(float(l[4:13]),float(l[13:21]),float(l[21:30]))
        except ValueError: pass
    return d
class Obs: pass
def loadobs(k,E,bias,cod,tmax=None,tmin=None):
    F=[r for r in json.load(open(f'{X}/obs/{k}.json')) if r[11]=='optical' and r[1] and r[17] is None and (r[12] is not None or r[3] in cod)]
    t=Time([r[0].rstrip('Z') for r in F],format='isot',scale='utc');ok=np.ones(len(F),bool)
    if tmin: ok=t.decimalyear>tmin
    if tmax: ok=t.decimalyear<tmax
    F=[r for r,q in zip(F,ok) if q];t=t[ok];o=Obs();o.F=F;tt=t.tt;o.t=t.tdb.jd1+t.tdb.jd2;n=len(F)
    ra=np.array([float(r[1]) for r in F]);de=np.array([float(r[2]) for r in F]);yr=t.decimalyear;o.yr=yr
    try: dut=np.nan_to_num(np.asarray(t.delta_ut1_utc,float))
    except Exception: dut=np.zeros(n)
    dut=np.clip(dut,-.9,.9);gst=erfa.era00(t.utc.jd1,t.utc.jd2+dut/86400);cb=erfa.c2i06a(tt.jd1,tt.jd2)
    g=np.zeros((n,3))
    for i,r in enumerate(F):
        if r[12] is not None and r[15] and 'ICRF' in r[15]: g[i]=np.array([float(r[j]) for j in(12,13,14)])*(1/AU if 'KM' in r[15] else 1);continue
        if r[12] is not None:
            lo,la,al=float(r[12]),np.radians(float(r[13])),float(r[14] or 0)/1000;N=6378.137/np.sqrt(1-.00669438*np.sin(la)**2);rc,rs=(N+al)*np.cos(la),(N*(1-.00669438)+al)*np.sin(la)
        else: lo,rc,rs=cod[r[3]];rc*=6378.137;rs*=6378.137
        a=gst[i]+np.radians(lo);g[i]=cb[i].T@np.array([rc*np.cos(a),rc*np.sin(a),rs])/AU
    o.obs=E.pos(o.t,True)+g
    hp=HEALPix(64,order='ring').lonlat_to_healpix(ra*u.deg,de*u.deg)
    for i,r in enumerate(F):
        c=MAP.get(r[4])
        if c: b=bias[hp[i],4*CAT[c]:4*CAT[c]+4];dt=yr[i]-2000;ra[i]-=(b[0]+dt*b[2]/1e3)/3600/np.cos(np.radians(de[i]));de[i]-=(b[1]+dt*b[3]/1e3)/3600
    s=np.zeros(n)
    for i,r in enumerate(F):
        ph=r[5]=='PHO' or (yr[i]<1990 and r[5]!='CCD');s[i]=2.5 if ph and yr[i]<1970 else 1.5 if ph else W.get(r[3],1.0 if r[4] and 'Gaia' not in r[4] else .8)
        if r[4] is None or r[4]=='UNK': s[i]=max(s[i],1.5)
        if r[3]=='704': s[i]=1.
    o.rnd=np.array([[float(r[8] or 0)*15,float(r[9] or 0)] for r in F]);key={}
    for i,r in enumerate(F): key.setdefault((r[3],int(o.t[i]-.0+.2)),[]).append(i)
    for v in key.values():
        if len(v)>4: s[v]*=np.sqrt(len(v)/4)
    o.s=np.c_[s,s];o.ra,o.de=ra,de;return o
class Model:
    def __init__(m,E,o,y0,t0):
        m.E,m.o,m.t0=E,o,t0;m.seg=[]
        for t1 in(o.t.min()-1,o.t.max()+1):
            h=grid(E,y0,t0,t1);tk=np.r_[t0,t0+np.cumsum(h)];T=(tk[:-1,None]+h[:,None]*C_[None]);m.seg.append((h,tk,E.pos(T.ravel()).reshape(len(h),NS,-1,3),E.sunv(T.ravel()).reshape(len(h),NS,3)))
    def calc(m,p):
        o=m.o;Q=[]
        for h,tk,P,V in m.seg:
            Y,F=integ(p[:6].copy(),h,P,V,m.E.gm,p[6]*1e-14,A_,B_);Q.append((tk,Y,F))
        R=np.empty((len(o.t),2))
        for (tk,Y,F),mask in zip(Q,(o.t<m.t0,o.t>=m.t0)):
            if not mask.any(): continue
            s=1 if tk[-1]>tk[0] else -1;x=tk[::s];y=Y[::s];f=F[::s]
            def at(t):
                i=np.clip(np.searchsorted(x,t)-1,0,len(x)-2);h=(x[i+1]-x[i])[:,None];q=((t-x[i])[:,None])/h
                # quintic Hermite from position, velocity, acceleration
                p0,p1=y[i,:3],y[i+1,:3];v0,v1=y[i,3:]*h,y[i+1,3:]*h;a0,a1=f[i,3:]*h*h,f[i+1,3:]*h*h;d=p1-p0
                return p0+q*v0+q**2*a0/2+q**3*(10*d-6*v0-4*v1-1.5*a0+.5*a1)+q**4*(-15*d+8*v0+7*v1+1.5*a0-a1)+q**5*(6*d-3*v0-3*v1-.5*a0+.5*a1)
            tt=o.t[mask];ob=o.obs[mask];lt=np.zeros(len(tt))
            for _ in range(3): r=at(tt-lt)-ob;d=np.linalg.norm(r,axis=1);lt=d/C
            R[mask]=np.c_[np.degrees(np.arctan2(r[:,1],r[:,0])),np.degrees(np.arcsin(r[:,2]/d))]
        dr=(o.ra-R[:,0]+180)%360-180;return np.c_[dr*np.cos(np.radians(o.de)),o.de-R[:,1]]*3600
    def fit(m,p,drift=True,it=9):
        n=7 if drift else 6;st=np.r_[[1e-8]*3,[1e-10]*3,1.];s=m.o.s;use=np.ones(len(s),bool);last=None
        for k in range(it):
            r=m.calc(p);J=[]
            for j in range(n): q=p.copy();q[j]+=st[j];q2=p.copy();q2[j]-=st[j];J.append((m.calc(q)-m.calc(q2))/(2*st[j]))
            J=np.array(J);c=((r/s)**2).sum(1)
            if k>=2: use=c<(9*max(1,np.median(c[use])/1.386))
            a=(J/s)[:,use].reshape(n,-1);sc=np.sqrt((a**2).sum(1));a/=sc[:,None];cov=np.linalg.inv(a@a.T);dx=-(cov@(a@(r/s)[use].ravel()))/sc
            p=p.copy();p[:n]+=dx;chi=(c[use]).sum()
            if k>4 and abs(dx/(np.sqrt(np.diag(cov))/sc)).max()<.02: break
        return p,np.sqrt(np.diag(cov))/sc,chi,int(use.sum()),len(use)
K=0.01720209895
def dadt(A2,a,e):
    # a_t = A2 (1/r)^2 [au/d^2]; da/dt = 2 a^2 v/GM * a_t, averaged over time; returns 1e-4 au/Myr
    E=np.linspace(0,2*np.pi,4001)[:-1];w=1-e*np.cos(E);r=a*w;v=K*np.sqrt(2/r-1/a)
    # A2 acts along the transverse direction: v_t = h/r
    h=K*np.sqrt(a*(1-e*e));vt=h/r
    return np.mean(2*a*a/K**2*vt*A2/r**2*w)*365.25e6*1e4
def run(k,E,bias,cod,tmax=None,tmin=None,quiet=False):
    o=loadobs(k,E,bias,cod,tmax,tmin);t0=round((o.t.min()+3*o.t.max())/4)+.5;v=hz(k+';',TLIST=f"'{t0}'")[0];y0=v[1:7];m=Model(E,o,y0,t0)
    p,e,chi,n,N=m.fit(np.r_[y0,0.]);p0,_,chi0,n0,_=m.fit(np.r_[y0,0.],False)
    s=E.k[0,10].compute(t0)/AU;vs=E.sunv(np.array([t0]))[0];r=np.linalg.norm(p[:3]-s);vv=p[3:6]-vs;a=1/(2/r-vv@vv/G[0]);h=np.cross(p[:3]-s,vv);ec=np.sqrt(max(0,1-h@h/G[0]/a))
    f=dadt(1e-14,a,ec);R=dict(id=k,dadt=p[6]*f,err=e[6]*f,A2=p[6],n=n,N=N,rms=(chi/(2*n))**.5,y0=float(o.yr.min()),y1=float(o.yr.max()),a=a,e=ec)
    return R
def setup():
    E=Eph();b=np.load(X+'/bias.npy') if os.path.exists(X+'/bias.npy') else None
    if b is None: b=np.loadtxt(X+'/deb/bias.dat',comments='!');np.save(X+'/bias.npy',b)
    return E,b,codes()
if __name__=='__main__':
    import time;Z=setup()
    for k in sys.argv[2:]:
        k,tm,tn=(k.split(':')+['',''])[:3];q=time.time()
        try: r=run(k,*Z,tmax=float(tm) if tm else None,tmin=float(tn) if tn else None);print(f"{k} {tm} da/dt {r['dadt']:.2f} +- {r['err']:.2f}  rms {r['rms']:.2f} used {r['n']}/{r['N']} {r['y0']:.0f}-{r['y1']:.0f} a {r['a']:.3f} {time.time()-q:.0f}s",flush=True)
        except Exception as x: print(k,'FAIL',repr(x)[:200],flush=True)
