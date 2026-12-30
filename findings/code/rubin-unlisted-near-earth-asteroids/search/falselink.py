# How often do two unrelated tracks pass as one asteroid? Real tracks, wrong partner, put at a random place inside the search circle.
import warnings; warnings.filterwarnings('ignore')
import signal,time,sys,multiprocessing as mp; from orb import *
f=pd.read_pickle('fast4.pkl'); d=pd.read_parquet('detections.parquet').sort_values('mjd'); D={k:g.drop_duplicates('visit') for k,g in d.groupby('track')}
def gate(a,b):
    dt=b.t-a.t; return .5<dt<4.3 and a.obj!=b.obj and np.hypot(a.vx-b.vx,a.vy-b.vy)<=.35*max(a.rate,b.rate)*max(1,dt**.5) and abs(a.mag-b.mag)<.9
def off(a,b):
    dt=b.t-a.t; ex=((b.ra-a.ra+180)%360-180)*np.cos(np.radians((a.dec+b.dec)/2))-(a.vx+b.vx)/2*dt; ey=b.dec-a.dec-(a.vy+b.vy)/2*dt; return ex,ey,.22*max(a.rate,b.rate)*dt*max(1,dt**.5)
class TO(Exception): pass
def bad(*a): raise TO
def fit(j):
    i,k,sx,sy=j; A=D[i]; B=D[k]; B=B.assign(ra=B.ra+sx/np.cos(np.radians(B.dec)),dec=B.dec+sy); th=lambda x:x.iloc[np.unique(np.linspace(0,len(x)-1,min(18,len(x))).astype(int))]; A,B=th(A),th(B); x=pd.concat([A,B]); nb=np.r_[np.zeros(len(A)),np.ones(len(B))]
    F=Fit(x.mjd.values,x.ra.values,x.dec.values,.12); b=None; signal.signal(signal.SIGALRM,bad)
    for z in (.08,.3,1.):
        signal.alarm(5)
        try: r=F.fit(z)
        except (Exception,TO): continue
        finally: signal.alarm(0)
        if b is None or r.cost<b.cost: b=r
    if b is None: return None
    n=len(x); rr=F.res(b.x); med=np.median(np.hypot(rr[:n],rr[n:]))*.12; s=max(np.hypot(np.median(rr[:n][nb==q]),np.median(rr[n:][nb==q]))*.12 for q in (0,1)); el=elements(F.state(b.x))
    return dict(i=i,k=k,na=len(D[i]),nb=len(D[k]),spa=f.span[i],spb=f.span[k],med=med,sys=s,a=el['a'],e=el['e'],q=el['q'],ok=(med<.25)&(s<.07)&(el['e']<1))
if __name__=='__main__':
    rng=np.random.default_rng(7); P=[(i,k) for i,a in f.iterrows() for k,b in f.iterrows() if gate(a,b)]; print('wrong pairs with similar speed and brightness:',len(P))
    # expected number that also fall inside the circle by chance: shift every later track by up to 1.5 deg, many times
    tot=0; S=400
    E=np.array([off(f.loc[i],f.loc[k]) for i,k in P]); real=(np.hypot(E[:,0],E[:,1])<E[:,2]).sum()
    for s in range(S): sh=rng.uniform(-1.5,1.5,(len(P),2)); tot+=(np.hypot(E[:,0]+sh[:,0],E[:,1]+sh[:,1])<E[:,2]).sum()
    print('in the circle for real:',real,'| by chance per search:',round(tot/S,2))
    J=[]; M=int(sys.argv[1])
    for m in rng.choice(len(P),M,replace=M>len(P)): i,k=P[m]; r=E[m,2]*np.sqrt(rng.random()); t=rng.uniform(0,2*np.pi); J.append((i,k,(-E[m,0]+r*np.cos(t)),(-E[m,1]+r*np.sin(t))))
    # control of the control: the 19 real ones through the same shortened fit
    o=pd.read_pickle('final19.pkl'); C=[]
    for ob in o.obj: s=f[f.obj==ob].sort_values('t'); C.append((s.index[0],s.index[1],0.,0.))
    t=time.time(); mp.set_start_method('fork')
    with mp.Pool(6) as p: R=p.map(fit,C+J,chunksize=1)
    c=[r for r in R[:len(C)]]; g=pd.DataFrame([r for r in R[len(C):] if r]); print('true links passing:',sum(bool(r and r['ok']) for r in c),'of',len(C)); print('wrong links fitted',len(g),'of',M,'passing',int(g.ok.sum()),f'{time.time()-t:.0f}s'); print(g.sort_values('med').head(12).round(3).to_string()); g.to_pickle('falselink.pkl')
