# joint fit: Gaia visits + CORALIE speeds, with switches. chi2 with free noise per era
import csv,json,sys,numpy as np, orbit as Orb
from scipy.optimize import least_squares
MJ=1/1047.5655; MS=.807; PLX=15.3251; T0=2457936.874771
g=np.array([[float(x) for x in r.values()] for r in csv.DictReader(open('e/gaia_transit_astrometry.csv'))]); 
tg=g[:,0]+2455197.5-T0; ps,pf,y,ey=g[:,1:].T
C=[r for r in csv.DictReader(open('e/coralie_rvs.csv')) if r['used']=='true']; tv=np.array([float(r['bjd_tdb']) for r in C])-T0; era=np.array([int(r['era']=='C14') for r in C])
hv=np.array([float(r['rv_kms'])*1000 for r in C]); he=np.array([float(r['rv_err_kms'])*1000 for r in C]); 
o=json.load(open('rvs.json'))['all']; ov=np.array([r['rv'] for r in o]); oe=np.array([r['err'] for r in o]); assert np.allclose([r['bjd']-T0 for r in o],tv,atol=1e-3)
SP=dict(header=(hv,he),ours=(ov,oe)); JIT=dict(header=(18.,6.),ours=(18.,6.))
s_,c_=np.sin(ps),np.cos(ps); yr=tg/365.25; BG=np.c_[s_,c_,s_*yr,c_*yr,pf]
def kep(t,P,e,tp): return Orb.kepler(2*np.pi*(((t-tp)/P)%1),e)
def cols(t,P,e,tp):
    E=kep(t,P,e,tp); return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),E
def vshape(t,P,e,tp,w):
    E=cols(t,P,e,tp)[2]; nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(nu+w)+e*np.cos(w)
def kamp(m,i,P,e): return 28.4329*m*np.sin(i)*(P/365.25)**(-1/3)*(MS+m*MJ)**(-2/3)/np.sqrt(1-e*e)
def a0(m,P): return ((P/365.25)**2*(MS+m*MJ))**(1/3)*m*MJ/(MS+m*MJ)*PLX
class F:
    def __init__(s,sp='header',eras=(0,1),trend=False,jump=None,gaia=True,rv=True,jit=None,mask=None):
        s.v,s.e=SP[sp]; s.k=np.isin(era,eras); 
        if mask is not None: s.k=s.k&mask
        j=np.array(jit or JIT[sp]); s.s=np.hypot(s.e,j[era])[s.k]; s.vv=s.v[s.k]; s.t=tv[s.k]; er=era[s.k]; s.gaia,s.rv=gaia,rv
        M=[(er==k)*1. for k in (0,1) if (er==k).any()]
        if trend: M.append(s.t/365.25)
        s.M=np.column_stack(M)/s.s[:,None]; s.extra=0
        if jump: r=np.zeros(s.M.shape[1]); r[0],r[1]=-1/jump[1],1/jump[1]; s.M=np.vstack([s.M,r]); s.extra=1; s.jr=jump[0]/jump[1]
        s.Q=np.linalg.qr(s.M)[0]; s.QG=np.linalg.qr(BG/ey[:,None])[0]; s.y=y/ey
    def parts(s,q,lin=False):
        P=np.exp(q[0]); e,tp,w,Om,ci,m=q[1:]; i=np.arccos(np.clip(ci,-1,1)); r1=np.zeros(0); r2=np.zeros(0)
        if s.gaia:
            x,z,_=cols(tg,P,e,tp); A=a0(m,P); a=x*np.cos(w)-z*np.sin(w); b=x*np.sin(w)+z*np.cos(w); n=a*np.cos(Om)-b*np.sin(Om)*ci; ea=a*np.sin(Om)+b*np.cos(Om)*ci
            r1=s.y-A*(s_*ea+c_*n)/ey; r1=r1-s.QG@(s.QG.T@r1)
        if s.rv:
            r2=(s.vv-kamp(m,i,P,e)*vshape(s.t,P,e,tp,w))/s.s
            if s.extra: r2=np.r_[r2,s.jr]
            if lin: L=np.linalg.lstsq(s.M,r2,rcond=None)[0]; cv=np.linalg.inv(s.M.T@s.M); return L,np.sqrt(np.diag(cv))
            r2=r2-s.Q@(s.Q.T@r2)
        return r1,r2
    def res(s,q): return np.concatenate(s.parts(q))
    def fit(s,seeds=None,n=12,P=None,rng=0,bP=(300,3000),em=.9):
        h=np.random.default_rng(rng); b=None; Z=list(seeds or [])
        for k in range(n): Z.append([np.log(h.uniform(780,900)),h.uniform(.05,.6),-136+h.normal(0,60),h.uniform(-1,7),h.uniform(-1,7),h.uniform(-.9,.9),3.])
        for q in Z:
            q=np.array(q,float); lo,hi=(np.log(bP[0]),np.log(bP[1])) if P is None else (np.log(P)-1e-6,np.log(P)+1e-6); q[0]=np.clip(q[0],lo+1e-7,hi-1e-7)
            r=least_squares(s.res,q,bounds=([lo,0,-5000,-20,-20,-1,0],[hi,em,5000,20,20,1,300]),x_scale=[.02,.1,40,.3,.3,.1,.3],max_nfev=150)
            if b is None or r.cost<b.cost: b=r
        J=b.jac; cv=np.linalg.pinv(J.T@J); b.err=np.sqrt(np.diag(cv)); return b
def show(tag,f,b):
    q=b.x; r1,r2=f.parts(q); P=np.exp(q[0]); L=f.parts(q,True) if f.rv else ([0],[0]); L2=' '.join('%.1f+-%.1f'%z for z in zip(*L))
    print('%-34s P %.0f+-%.0f e %.2f+-%.2f w %.0f Om %.0f i %.0f m %.2f+-%.2f K %.0f | chi2 sky %.1f speeds %.1f sum %.1f | %s'%(tag,P,b.err[0]*P,q[1],b.err[1],np.degrees(q[3])%360,np.degrees(q[4])%360,np.degrees(np.arccos(q[5])),q[6],b.err[6],kamp(q[6],np.arccos(q[5]),P,q[1]),(r1**2).sum(),(r2**2).sum(),2*b.cost,L2),flush=True)
if __name__=='__main__':
    r0=y/ey; f=F(); r=f.y-f.QG@(f.QG.T@f.y); print('no orbit: sky chi2 %.1f for %d visits'%((r**2).sum(),len(y)))
    for tag,k in {'sky only':dict(rv=False),'entry: all header':{},'2016-20 header':dict(eras=(1,)),'all ours':dict(sp='ours'),'2016-20 ours':dict(sp='ours',eras=(1,)),'speeds only 2016-20 ours':dict(sp='ours',eras=(1,),gaia=False),'all header + drift':dict(trend=True),'2016-20 ours + drift':dict(sp='ours',eras=(1,),trend=True),'2016-20 header + drift':dict(eras=(1,),trend=True)}.items():
        f=F(**k); show(tag,f,f.fit())
