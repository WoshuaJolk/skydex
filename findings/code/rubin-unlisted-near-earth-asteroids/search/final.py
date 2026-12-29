import warnings; warnings.filterwarnings('ignore')
import signal,sys; from orb import *; from linkall import loadn; from orball import moid; import multiprocessing as mp
f=pd.read_pickle('fast4.pkl'); import re
o0=pd.read_pickle('orbits.pkl'); p=pd.read_pickle('pairs3.pkl'); p=p[(p.med<.25)&(p.sys<.07)]; ob=set(f.obj[int(i)] for i in p.i)|set(f[f.grp==g].obj.iloc[0] for g in o0[(o0.pneo>.99)&(o0.grp!=158)].grp); N=pd.read_parquet('neo.parquet').dropna(subset=['e','q','i','om','w'])
def bad(*a): raise TimeoutError
def run(g):
    s=f[f.obj==g].sort_values('t'); D=[]
    for _,r in s.iterrows():
        d=loadn(r.night); d=d[d.measurement_id.isin(r.ids)].drop_duplicates('visit').sort_values('mjd'); D.append(d.iloc[np.linspace(0,len(d)-1,min(len(d),40)).astype(int)].assign(night=r.night))
    d=pd.concat(D); F=Fit(d.mjd.values,d.ra.values,d.dec.values,.12); best=None; signal.signal(signal.SIGALRM,bad)
    for z in (.05,.1,.25,.6):
        signal.alarm(9)
        try: r=F.fit(z)
        except (Exception,TimeoutError): continue
        finally: signal.alarm(0)
        if best is None or r.cost<best.cost: best=r
    for _ in range(2):
        rr=F.res(best.x); n=len(d); q=np.hypot(rr[:n],rr[n:]); d=d[q<max(3.5,3*np.median(q))]; F=Fit(d.mjd.values,d.ra.values,d.dec.values,.12); best=F.fit(np.exp(best.x[4]),best.x[5])
    n=len(d); rr=F.res(best.x); chi=np.sum(rr**2)/(2*n-6); nb=d.night.values; sysr=max(np.hypot(rr[:n][nb==k].mean(),rr[n:][nb==k].mean())*.12 for k in set(nb)); cov=np.linalg.pinv(best.jac.T@best.jac)*max(1,chi)*2
    P=np.random.default_rng(3).multivariate_normal(best.x,cov,250); Y=np.array([F.state(v) for v in P]); E=pd.DataFrame([elements(v) for v in Y]); y=F.state(best.x); el=elements(y); z=np.exp(best.x[4]); R=np.linalg.norm(y[:3]); ph=np.degrees(np.arccos(np.clip((R*R+z*z-np.linalg.norm(F.O0)**2)/(2*R*z),-1,1))); m=31.4-2.5*np.log10(np.median(d.psfflux)); T=np.tan(np.radians(ph/2)); H=m-5*np.log10(R*z)+2.5*np.log10(.85*np.exp(-3.33*T**.63)+.15*np.exp(-1.87*T**1.22)); M=[moid(v) for v in Y[:60]]
    sg=lambda c,fl: max(E[c].std()*2,fl); dl=lambda a,b: abs((a-b+180)%360-180)
    DD=np.sqrt(((N.q-el['q'])/sg('q',.02))**2+((N.e-el['e'])/sg('e',.03))**2+((N.i-el['i'])/sg('i',.4))**2+(dl(N.om,el['om'])/max(sg('om',4),4/np.sin(np.radians(max(el['i'],2)))*.08))**2+(dl(N.om+N.w,el['om']+el['w'])/sg('w',5))**2); k=DD.idxmin()
    # gap to Earth within +-40 d
    G=grid(F.t0-41,F.t0+41); tt=np.arange(F.t0-40,F.t0+40,.5); 
    signal.alarm(20)
    try: ds=np.linalg.norm(prop(y,F.t0,tt,G)-G[0][1](tt),axis=1); j=ds.argmin(); near=(ds[j],tt[j])
    except TimeoutError: near=(np.nan,np.nan)
    finally: signal.alarm(0)
    return dict(obj=g,nights='+'.join(str(x)[-3:] for x in sorted(s.night.unique())),nn=s.night.nunique(),dots=int(s.n.sum()),rms=np.sqrt(np.mean(rr**2))*.12,sys=sysr,dist=z,dz=z*np.sqrt(cov[4,4]),a=el['a'],e=el['e'],i=el['i'],q=el['q'],q1=E.q.quantile(.025),q2=E.q.quantile(.975),pneo=((E.q<1.3)&(E.e<1)).mean(),moid=moid(y),m1=np.quantile(M,.05),m2=np.quantile(M,.95),mag=m,H=H,size=1329/np.sqrt(.14)*10**(-H/5)*1000,near=near[0],tnear=near[1],closest_known=N.pdes[k],DD=DD[k],y=y,t0=F.t0,Y=Y)
if __name__=='__main__':
    mp.set_start_method('fork')
    with mp.Pool(6) as pool: O=pool.map(run,sorted(ob),chunksize=1)
    o=pd.DataFrame(O).sort_values('H'); o.to_pickle('final19.pkl'); from astropy.time import Time; o['tnear']=[Time(t,format='mjd').iso[:10] if t==t else '' for t in o.tnear]; print(o.drop(columns=['y','t0','Y']).round(3).to_string(index=False))
