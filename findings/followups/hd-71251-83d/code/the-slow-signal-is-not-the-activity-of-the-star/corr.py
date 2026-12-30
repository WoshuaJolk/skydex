# do the speeds follow the activity? nights as in the entry; free zero point per state of the instrument
import json,csv,numpy as np
from scipy.stats import spearmanr
from scipy.optimize import minimize
N=list(csv.DictReader(open('e/nightly_speeds.csv'))); A=json.load(open('act.json')); f=lambda k:np.array([float(r[k]) for r in N])
t,v,e,st,z,slow,m83=[f(k) for k in('bjd_tdb','speed_ms','error_ms','state','speed_minus_zero_point_ms','long_signal_ms','model_83_days_ms')]; st=st.astype(int)-1; at=np.array([a['bjd'] for a in A]); O=np.array([[s==k for k in range(3)] for s in st],float); yr=2000+(t-2451544.5)/365.25
X={}
for n in('S','Ha','Ha16','Na','He'):
    x=np.array([a[n] for a in A]); X[n]=np.array([np.mean(x[np.floor(at)==np.floor(T)]) for T in t])
def clean(x):   # offset per state out, outliers clipped
    r=x.copy()
    for k in range(3): r[st==k]-=np.median(r[st==k])
    s=1.4826*np.median(abs(r)); return np.clip(r,-4*s,4*s)/s
r=z-m83; rng=np.random.default_rng(1); sea=np.floor(yr+.3).astype(int)+100*st
print('speeds without the 83 days against activity (rank correlation, chance from shifting the activity series in time within states)')
def shift(x):
    y=x.copy()
    for k in range(3): i=np.where(st==k)[0]; y[i]=np.roll(x[i],rng.integers(1,len(i)))
    return y
for n in X:
    x=clean(X[n]); c=spearmanr(r,x)[0]; sh=np.array([spearmanr(r,shift(x))[0] for _ in range(2000)]); us=[u for u in np.unique(sea) if (sea==u).sum()>=2]; b=np.array([[np.median(r[sea==u]),np.median(x[sea==u])] for u in us]); rr=r-np.array([np.median(r[sea==u]) for u in sea]); xx=x-np.array([np.median(x[sea==u]) for u in sea])
    print('%-5s all nights %.2f (chance %.1f%%); season medians %.2f (%d seasons, p %.2f); inside seasons %.2f (p %.3f); with the 83-day model %.2f'%(n,c,100*(abs(sh)>=abs(c)).mean(),*[spearmanr(*b.T)[0],len(b),spearmanr(*b.T)[1]],*spearmanr(rr,xx),spearmanr(m83,x)[0]))
# periods in the activity
F=np.arange(1/9000,1/1.5,1/(6*np.ptp(t)))
Q0=np.linalg.qr(O)[0]
def pgs(Y):   # share of the scatter explained by a sine at each period, for many series at once
    Y=np.atleast_2d(Y); Y=Y-(Y@Q0)@Q0.T; P=[]
    for ff in np.array_split(F,80):
        a=2*np.pi*np.outer(ff,t); C,D=(x-(x@Q0)@Q0.T for x in(np.cos(a),np.sin(a))); cc,dd,cd=(C*C).sum(1),(D*D).sum(1),(C*D).sum(1); u,z=Y@C.T,Y@D.T; P.append((u*u*dd+z*z*cc-2*u*z*cd)/np.maximum(cc*dd-cd*cd,1e-9))
    return np.hstack(P)/(Y*Y).sum(1)[:,None]
pg=lambda x:pgs(x)[0]
for n in('S','Ha','Ha16'):
    p=pg(clean(X[n])); near=lambda P:p[abs(F-1/P)<1.5/np.ptp(t)].max(); i=[]; q=p.copy()
    for _ in range(5): k=q.argmax(); i.append('%.1f d %.2f'%(1/F[k],p[k])); q[abs(F-F[k])<2/np.ptp(t)]=0
    mx=pgs(np.array([rng.permutation(clean(X[n])) for _ in range(300)])).max(1); print(n,'strongest',i,'| at 83.18: %.3f, at 4230: %.3f, at 27.2: %.3f'%(near(83.18),near(4230),near(27.2)),'| 300 shuffles: 99%% %.2f'%np.percentile(mx,99))
# models: 83 d circular+first harmonic, plus slow sine / activity / both
def fit(cols,extra=None):
    def g(p):
        w=1/(e**2+np.exp(2*np.array(p[-3:]))[st]); M=[O]+[np.cos(2*np.pi*k*t/83.182) for k in(1,2)]+[np.sin(2*np.pi*k*t/83.182) for k in(1,2)]+cols
        if extra: M+=[np.cos(2*np.pi*t/np.exp(p[0])),np.sin(2*np.pi*t/np.exp(p[0]))]
        M=np.column_stack(M); s=np.sqrt(w); c=np.linalg.lstsq(M*s[:,None],v*s,rcond=None)[0]; return ((v-M@c)**2*w).sum()-np.log(w).sum(),c,M.shape[1]
    b=min((minimize(lambda p:g(p)[0],([np.log(P)] if extra else [])+[2.5]*3,method='Nelder-Mead',options=dict(maxiter=3000,xatol=1e-4,fatol=1e-3)) for P in((3500,4300,6000) if extra else(0,))),key=lambda q:q.fun); G=g(b.x); return b.fun+(G[2]+3+bool(extra))*np.log(len(t)),b.x,G[1]
R={}
for nm,cols,ex in(('83 d only',[],0),('+S',[clean(X['S'])],0),('+Ha',[clean(X['Ha'])],0),('+Ha16',[clean(X['Ha16'])],0),('+slow sine',[],1),('+slow sine+S',[clean(X['S'])],1),('+slow sine+Ha',[clean(X['Ha'])],1)):
    b,x,c=fit(cols,ex); R[nm]=b; print('%-15s BIC %.1f'%(nm,b),'noise',np.exp(x[-3:]).round(1),'slow period %.0f d'%np.exp(x[0]) if ex else '','83-day size %.1f'%np.hypot(c[3],c[5]),'activity term %.1f m/s per scatter'%c[7] if cols else '')
print('season: nights, speed without 83 d, S, Ha (in units of scatter)')
for u in np.unique(sea): k=sea==u; print('%d state %d n %2d speed %6.1f slow model %6.1f  S %5.2f Ha %5.2f'%(u%100+2000,u//100+1 if 0 else st[k][0]+1,k.sum(),np.median(r[k]),np.median(slow[k]),np.median(clean(X['S'])[k]),np.median(clean(X['Ha'])[k])))
