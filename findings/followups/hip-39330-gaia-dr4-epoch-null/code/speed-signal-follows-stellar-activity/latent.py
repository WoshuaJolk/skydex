# orbit against activity with noisy indicators: one hidden activity curve drives speed, line width and calcium; each indicator has its own noise per spectrograph
import sys,numpy as np
from scipy.linalg import solve_triangular,cho_factor
from fit import load,ALL,TIE,wave,H,C,PAP
from scipy.optimize import minimize
from concurrent.futures import ProcessPoolExecutor
def setup(sel,v0=23180):
    I,t,v,e,fw,S=load(sel); ins=[i for i in ALL if i in set(I)]; n=len(t); hp=np.char.startswith(I,'H')
    f=(fw-7580)/20*np.where(hp,1,1)  ; f=np.where(hp,f,(fw-8850)/20*8.75/7.55); s=(S-.21)/.02
    m=np.isfinite(s); y=np.r_[v-v0,f,s[m]]; kind=np.r_[np.zeros(n),np.ones(n),2*np.ones(m.sum())].astype(int); T=np.r_[t,t,t[m]]; II=np.r_[I,I,I[m]]
    # zero points: every spectrograph for speed and width; calcium one per family
    B=[(kind==0)&(II==i) for i in ins]+[(kind==1)&(II==i) for i in ins]+[(kind==2)&np.isin(II,g) for g in(('H03','H15'),('C98',),('C07','C14')) if ((kind==2)&np.isin(II,g)).any()]
    g=np.where(kind==0,np.where(np.char.startswith(II,'H'),0,1),np.where(kind==1,np.select([np.char.startswith(II,'H'),II=='C98',np.isin(II,('C07','C14')),np.char.endswith(II,'TER')],[2,3,4,5],6),np.where(np.char.startswith(II,'H'),7,8)))
    dt=abs(T[:,None]-T); same=(kind[:,None]==0)&(kind==0)
    return dict(y=y,T=T,kind=kind,B=np.array(B)*1.,g=g,e2=np.r_[e**2,0*y[n:]],dt=dt,E10=np.exp(-dt/10),same=same,ins=ins,v=v,t=t,n=n)
# parameters (logs unless noted): 0 slow size, 1 slow time /500 d, 2 fast size, 3 speed per width unit (linear), 4 calcium per width unit (linear), 5 extra speed rotation noise, 6.. noise of the 9 groups
P0=np.r_[np.log(2),0,np.log(1),7,1.0,np.log(3),np.log(2.),np.log(4.),np.log(.4),np.log(1.5),np.log(1.5),np.log(6),np.log(1),np.log(.4),np.log(1.)]
SD=np.r_[1,.7,1,6,.6,.7,.6,.6,.8,.8,.8,.8,.8,.8,.8]
def like(p,D,X,act=True,full=False,y=None):
    y=D['y'] if y is None else y; a=np.where(D['kind']==0,p[3] if act else 0,np.where(D['kind']==1,1,p[4]))
    tau=500*np.exp(p[1]); r=D['dt']/tau; Kc=np.exp(2*p[0])*(1+np.sqrt(3)*r)*np.exp(-np.sqrt(3)*r)+np.exp(2*p[2])*D['E10']
    K=np.outer(a,a)*Kc+np.exp(2*p[5])*D['E10']*D['same']; K[np.diag_indices_from(K)]+=D['e2']+np.exp(2*p[6+D['g']])+1e-6
    try: L=np.linalg.cholesky(K)
    except np.linalg.LinAlgError: return (-1e9,None,None) if full else -1e9
    Z=solve_triangular(L,np.c_[y,X],lower=True,check_finite=False); yy,Z=Z[:,0],Z[:,1:]; ex=[]; ye=[]; ins=D['ins']
    for (i,j),(d,s) in TIE.items():
        if i in ins and j in ins: q=np.zeros(X.shape[1]); q[ins.index(i)]=-1; q[ins.index(j)]=1; ex.append(q/s); ye.append(d/s)
    if ex: Z=np.vstack([Z,ex]); yy=np.r_[yy,ye]
    N=Z.T@Z; b=np.linalg.solve(N,Z.T@yy); rr=yy-Z@b; l=-.5*rr@rr-np.log(np.diag(L)).sum()-.5*(((p-P0)/SD)**2).sum()
    return (l,b,np.linalg.inv(N)) if full else l
def fit(D,P=None,act=True,p0=None,y=None,waves=None):
    X=D['B'].T
    if P: X=np.c_[X,np.array([w*(D['kind']==0) for w in wave(D['T'],P)]).T]
    o=minimize(lambda p:-like(p,D,X,act,y=y),P0 if p0 is None else p0,method='L-BFGS-B',options=dict(maxiter=60,ftol=1e-6)); l,b,cv=like(o.x,D,X,act,True,y)
    r=dict(l=l,p=o.x,P=P)
    if P: c=b[-2:]; K=np.hypot(*c); g=c/K; r.update(K=K,eK=np.sqrt(g@cv[-2:,-2:]@g),peak=2017.5+np.arctan2(c[1],c[0])/2/np.pi*P/365.25)
    return r
def job(a):
    sel,P,act=a; D=setup(sel); R=[]
    for k in range(3): p=P0+SD*.7*np.random.default_rng(k).standard_normal(len(P0))*(k>0); R.append(fit(D,P,act,p))
    return max(R,key=lambda r:r['l'])
if __name__=='__main__':
    PG=np.geomspace(700,9000,18)
    for nm,sel in[(n,q) for n,q in(('HARPS',H),('paper',PAP),('archive',H+C),('all',ALL)) if n in sys.argv[2:]]:
        J=[(sel,P,act) for act in(False,True) for P in(None,4650.,*PG)]
        with ProcessPoolExecutor(int(sys.argv[1])) as ex: R=list(ex.map(job,J))
        l0=R[0]['l']; k=len(PG)+2
        for i,act in enumerate((False,True)):
            q=R[i*k:(i+1)*k]; f=lambda r:'dlnL %.1f'%(r['l']-l0)+(' K %.1f+-%.1f P %.0f peak %.1f'%(r['K'],r['eK'],r['P'],r['peak']) if r['P'] else '')+(' speed per 20 m/s of width %.1f, slow time %.0f d'%(r['p'][3],500*np.exp(r['p'][1])) if act else '')
            print(nm,('activity in speeds' if act else 'no activity'),'| no planet',f(q[0])); print('   4650 d',f(q[1])); print('   best',f(max(q[2:],key=lambda r:r['l'])))
