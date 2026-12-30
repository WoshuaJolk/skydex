import warnings; warnings.filterwarnings('ignore')
from orb import *; from linkall import loadn; import multiprocessing as mp; from orball import moid
f=pd.read_pickle('fast3.pkl'); o=pd.read_pickle('orbits.pkl'); multi=set(f[f.grp.isin(o.grp)].index)
S=f[(~f.mpc.str.contains(r'\(0\.\d'))&(~f.known.str.contains(r'0\.\d\dd/0\.0[01]'))]
P=[]
for i,a in S.iterrows():
    for j,b in S.iterrows():
        dt=b.t-a.t
        if not .5<dt<4.3 or a.grp==b.grp: continue
        if np.hypot(a.vx-b.vx,a.vy-b.vy)>.35*max(a.rate,b.rate)*max(1,dt**.5): continue
        ex=((b.ra-a.ra+180)%360-180)*np.cos(np.radians((a.dec+b.dec)/2))-(a.vx+b.vx)/2*dt; ey=b.dec-a.dec-(a.vy+b.vy)/2*dt
        if np.hypot(ex,ey)<.22*max(a.rate,b.rate)*dt*max(1,dt**.5) and abs(a.mag-b.mag)<.9: P.append((i,j,round(np.hypot(ex,ey),3)))
def fit(p):
    D=[]
    for i in p[:2]:
        r=f.loc[i]; d=loadn(r.night); d=d[d.measurement_id.isin(r.ids)].drop_duplicates('visit').sort_values('mjd'); D.append(d.iloc[np.linspace(0,len(d)-1,min(45,len(d))).astype(int)])
    d=pd.concat(D); F=Fit(d.mjd.values,d.ra.values,d.dec.values,.12); b=None
    import signal
    def bad(*a): raise TimeoutError
    signal.signal(signal.SIGALRM,bad)
    for z in (.05,.1,.2,.5,1.):
        signal.alarm(12)
        try: r=F.fit(z)
        except (Exception,TimeoutError): continue
        finally: signal.alarm(0)
        if b is None or r.cost<b.cost: b=r
    if b is None: return None
    n=len(d); rr=F.res(b.x); q=np.hypot(rr[:n],rr[n:]); med=np.median(q)*.12; nb=d.night if 'night' in d else np.floor(d.mjd.values-.5); sysr=max(np.hypot(np.median(rr[:n][nb==k]),np.median(rr[n:][nb==k]))*.12 for k in set(nb)); el=elements(F.state(b.x))
    return dict(i=p[0],j=p[1],sep=p[2],n1=len(D[0]),n2=len(D[1]),med=med,sys=sysr,dist=np.exp(b.x[4]),a=el['a'],e=el['e'],inc=el['i'],q=el['q'],m1=f.mag[p[0]],m2=f.mag[p[1]],r1=f.rate[p[0]],r2=f.rate[p[1]],nights=f"{f.night[p[0]]}+{f.night[p[1]]}")
if __name__=='__main__':
    print(len(S),'tracks',len(P),'possible pairs',flush=True); mp.set_start_method('fork')
    with mp.Pool(6) as p: R=[r for r in p.map(fit,P,chunksize=1) if r]
    R=pd.DataFrame(R).sort_values('med'); R.to_pickle('pairs3.pkl'); print(R[R.med<.5].round(3).to_string())
