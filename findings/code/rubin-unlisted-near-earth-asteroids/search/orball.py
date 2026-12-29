import warnings; warnings.filterwarnings('ignore')
from orb import *; from linkall import loadn; import multiprocessing as mp
f=pd.read_pickle('fast3.pkl')
def moid(y,n=720):
    # min distance between osculating ellipse and Earth's orbit (circular-ish ellipse from JPL mean elements)
    el=elements(y); th=np.linspace(0,2*np.pi,n,endpoint=False)
    def ell(a,e,i,om,w):
        p=a*(1-e*e); r=p/(1+e*np.cos(th)); i,om,w=np.radians([i,om,w]); u=th+w
        ok=r>0
        return np.c_[r*(np.cos(om)*np.cos(u)-np.sin(om)*np.sin(u)*np.cos(i)),r*(np.sin(om)*np.cos(u)+np.cos(om)*np.sin(u)*np.cos(i)),r*np.sin(u)*np.sin(i)][ok&(r<6)]
    from scipy.spatial import cKDTree
    A=ell(el['a'],el['e'],el['i'],el['om'],el['w']); B=ell(1.0,.0167,0,0,102.95); return cKDTree(B).query(A)[0].min()
def run(g):
    s=f[f.grp==g].sort_values('t'); D=[]
    for _,r in s.iterrows():
        d=loadn(r.night); d=d[d.measurement_id.isin(r.ids)].drop_duplicates('visit').sort_values('mjd'); 
        if len(d)>45: d=d.iloc[np.linspace(0,len(d)-1,45).astype(int)]
        D.append(d)
    d=pd.concat(D); best=None
    f0=Fit(d.mjd.values,d.ra.values,d.dec.values,.12)
    for z in (.03,.08,.2,.45,.9,1.6):
        try: r=f0.fit(z)
        except Exception: continue
        if best is None or r.cost<best.cost: best=r
    if best is None: return g,None
    for _ in range(2):
        rr=f0.res(best.x); n=len(d); q=np.hypot(rr[:n],rr[n:]); ok=q<max(3.3,3*np.median(q)); d=d[ok]; f0=Fit(d.mjd.values,d.ra.values,d.dec.values,.12)
        try: best=f0.fit(np.exp(best.x[4]),best.x[5])
        except Exception: break
    n=len(d); rr=f0.res(best.x); chi=np.sum(rr**2)/(2*n-6); cov=np.linalg.pinv(best.jac.T@best.jac)*max(1,chi)*1.5
    P=np.random.default_rng(3).multivariate_normal(best.x,cov,300); Y=[f0.state(p) for p in P]; E=pd.DataFrame([elements(v) for v in Y]); y=f0.state(best.x); el=elements(y); z=np.exp(best.x[4]); R=np.linalg.norm(y[:3])
    # nightly mean residual (arcsec): systematic check
    nb=np.floor(d.mjd.values-.5); sysr=max(np.hypot(rr[:n][nb==k].mean(),rr[n:][nb==k].mean())*.12 for k in set(nb))
    ph=np.degrees(np.arccos(np.clip((R*R+z*z-np.linalg.norm(f0.O0)**2)/(2*R*z),-1,1))); m=31.4-2.5*np.log10(np.median(d.psfflux)); T=np.tan(np.radians(ph/2)); H=m-5*np.log10(R*z)+2.5*np.log10(.85*np.exp(-3.33*T**.63)+.15*np.exp(-1.87*T**1.22))
    neo=((E.q<1.3)&(E.e<1)).mean(); hyp=(E.e>=1).mean()
    return g,dict(grp=g,nights='+'.join(str(x) for x in s.night),nn=s.night.nunique(),n=n,rms=np.sqrt(np.mean(rr**2))*.12,sys=sysr,dist=z,dz=z*np.sqrt(cov[4,4]),a=el['a'],a1=E.a.quantile(.05),a2=E.a.quantile(.95),e=el['e'],i=el['i'],q=el['q'],q1=E.q.quantile(.05),q2=E.q.quantile(.95),H=H,mag=m,pneo=neo,phyp=hyp,moid=moid(y),y=y,t0=f0.t0,Y=np.array(Y[:200]),x=best.x)
if __name__=='__main__':
    mp.set_start_method('fork'); g=f.groupby('grp').agg(nn=('night','nunique'),unk=('mpc',lambda m:(~m.str.contains(r"\(0\.\d'\)",regex=True)).all()),kn=('known',lambda k:k.str.contains(r'0\.0\dd/0\.00',regex=True).any())); 
    G=g[(g.nn>1)&g.unk&~g.kn].index.tolist()+g[(g.nn>2)&~g.unk].index.tolist()[:2]
    with mp.Pool(6) as p: O=[r for k,r in p.imap_unordered(run,G) if r]
    o=pd.DataFrame(O).sort_values('q'); o.to_pickle('orbits.pkl'); print(o.drop(columns=['y','t0','Y','x']).round(3).to_string())
