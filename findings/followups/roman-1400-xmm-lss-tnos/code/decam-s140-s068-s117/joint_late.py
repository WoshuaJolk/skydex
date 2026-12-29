"""Refit Roman (first + later) with all DECam images: does one orbit still fit everything?"""
import sys; from search import *; from refine import like
i=sys.argv[1]; o=objs([i])[i]; n1=len(o.t); R=[r for r in csv.DictReader(open('../lra/positions.csv')) if r['id']==i and r['part']=='later']
q=np.array([[float(v) for v in r.values()] for r in csv.DictReader(open('../lra/roman.csv'))]); RM=CubicHermiteSpline(q[:,0],q[:,1:4],q[:,4:7]); print(i,'ephemerides agree to km',round(np.abs(RM(o.t)-o.ob).max()*1.496e8,2))
t2=utc2tdb([float(r['mjd_utc_mid']) for r in R]); y2=o.proj(o.unit(np.array([float(r['ra_deg']) for r in R]),np.array([float(r['dec_deg']) for r in R]))); e2=np.hypot([float(r['err_mas'])/1000 for r in R],.006); day=np.floor(t2)
tt=np.r_[o.t,t2]; oo=np.r_[o.ob,RM(t2)]; Y=np.vstack([o.obsxy,y2]); er=np.r_[o.err,e2]
p0,_=pickle.load(open(f'final_{i}.pkl','rb')); pf=p0.copy(); A=load(o,files(i))+load(o,sorted(glob.glob(f'hold/{i}_*.npz')),static=False); T,buf,meta,s=pack(A); td=utc2tdb(T); ob=obs_ctio(T); st=np.array([.01,.01,.01,.01,1e-7,1e-6]); fd=lambda p:o.proj(o.sky(p,td,ob)[0]).ravel()
def go(use,lam,p0,N=16000):
    W=np.r_[1/er[use],1/er[use]]; fr=lambda p:o.proj(o.sky(p,tt[use],oo[use])[0]).T.ravel(); y=Y[use].T.ravel(); rng=np.random.default_rng(1)
    for _ in range(3):
        R0,D0=fr(p0),fd(p0); JR=np.stack([fr(p0+st*np.eye(6)[k])-R0 for k in range(6)],1); JD=np.stack([fd(p0+st*np.eye(6)[k])-D0 for k in range(6)],1)
        def L(q): u,w=like(D0+JD@q,buf,meta,s,PX); r=(y-R0-JR@q)*W; return lam*.5*max(u,0)**2/w-.5*r@r,u/w**.5,r@r
        H=(JR*W[:,None]).T@(JR*W[:,None])+JD.T@JD/len(T)*400/.45**2; C=np.linalg.cholesky(np.linalg.inv(H)); x=np.zeros(6); l=L(x); b=(l,x)
        for k in range(N//3):
            xn=x+C@rng.standard_normal(6)*.6; ln=L(xn)
            if np.log(rng.random())<ln[0]-l[0]: x,l=xn,ln
            if l[0]>b[0][0]: b=(l,x)
        p0=p0+b[1]*st
    return p0,b[0]
al=np.arange(len(tt)); p,b=go(al,1,p0); r=(Y-o.proj(o.sky(p,tt,oo)[0])); c=((r/er[:,None])**2).sum(1); print('  joint all: DECam score',round(b[1],2),'Roman chi2 first',round(c[:n1].sum(),1),'/',2*n1,'later',round(c[n1:].sum(),1),'/',2*len(R)); a=o.elems(p); print('  a e i r',np.round(a,4),'q',round(a[0]*(1-a[1]),3),'DECam path shift from final max"',np.abs((fd(p)-fd(pf))).max().round(3))
# Roman alone, free
W=np.r_[1/er,1/er]; pr=p.copy()
for _ in range(6):
    f=lambda k:o.proj(o.sky(k,tt,oo)[0]).T.ravel(); f0=f(pr); s2=np.array([.01,.01,.01,.01,1e-5,1e-5]); J=np.stack([(f(pr+s2*np.eye(6)[k])-f0) for k in range(6)],1)*W[:,None]; q,*_=np.linalg.lstsq(J,(Y.T.ravel()-f0)*W,rcond=None); pr=pr+q*s2
rr=(Y-o.proj(o.sky(pr,tt,oo)[0])); cc=((rr/er[:,None])**2).sum(1); print('  Roman alone: chi2',round(cc.sum(),1),'/',2*len(tt)-6,'later part',round(cc[n1:].sum(),1),'dist',round(1/pr[4],3))
mo=np.array([-1.,.5]);
v=np.gradient(o.proj(o.sky(p,tt,oo)[0]),tt,axis=0,edge_order=1); u=v/np.linalg.norm(v,axis=1)[:,None]
for d in np.unique(np.floor(tt)): k=np.floor(tt)==d; print('   day',int(d),'n',k.sum(),'along',round(1000*(r[k]*u[k]).sum(1).mean(),1),'across',round(1000*(r[k,0]*u[k,1]-r[k,1]*u[k,0]).mean(),1),'expected error',round(1000*er[k].mean()/k.sum()**.5,1))
