"""S067 with first and later Roman positions; S009 with first positions. Finer grid of allowed orbits."""
from orb import *; import pickle,sys
q=np.array([[float(v) for v in r.values()] for r in csv.DictReader(open('../lra/roman.csv'))]); RM=CubicHermiteSpline(q[:,0],q[:,1:4],q[:,4:7])
def objB(i):
    R=[r for r in csv.DictReader(open('../lra/positions.csv')) if r['id']==i]; o=Obj([r for r in R if float(r['mjd_utc_mid'])<61400.9]) ; o=Obj.__new__(Obj)
    o.id=i; o.t=utc2tdb([float(r['mjd_utc_mid']) for r in R]); ra=np.array([float(r['ra_deg']) for r in R]); de=np.array([float(r['dec_deg']) for r in R]); o.err=np.hypot([float(r['err_mas'])/1000 for r in R],.006); o.ob=RM(o.t)
    f=objs([i])[i]; o.h,o.e,o.n,o.o0=f.h,f.e,f.n,f.o0; o.obsxy=o.proj(o.unit(ra,de)); return o
def fam(o,lo,hi,nd,nv,emax=.98):
    out=[]
    for d in np.linspace(lo,hi,nd):
        for vr in np.linspace(-.0038,.0038,nv):
            try: p,c,cov=o.fit4(1/d,vr)
            except Exception: continue
            a,e,i,r=o.elems(p)
            if a>0 and e<emax: out.append((p,c,cov,a,e,i))
    m=min(x[1] for x in out); return [x for x in out if x[1]<m+16]
if __name__=='__main__':
    i=sys.argv[1]; o=objB(i); F=fam(o,*[float(x) for x in sys.argv[2:4]],61,41); c=np.array([x[1] for x in F]); d=np.array([1/x[0][4] for x in F]); w=np.exp(-.5*(c-c.min())); print(i,'positions',len(o.t),'n',len(F),'chi2',c.min().round(1),'/',2*len(o.t)-6,'d range',d.min().round(2),d.max().round(2),'mean',(w@d/w.sum()).round(3),'sd',np.sqrt(w@(d-w@d/w.sum())**2/w.sum()).round(3)); pickle.dump(F,open(f'famB_{i}.pkl','wb'))
    from search import Track
    for nm,m in(('2024',np.arange(60530.,60650,8)),('2024-26',np.arange(60530.,61010,12))):
        K=Track(o,F,m); Q,ch=K.grid(); print('  ',nm,'nodes(default step)',len(Q),'offset directions max"',np.abs(K.D).max(1).round(2),'offsets',len(K.off()),'poly residual"',K.res.round(3)); g=K.poly(Q)@K.K; print('   spread of path "',np.ptp(g,axis=0).max().round(0))
