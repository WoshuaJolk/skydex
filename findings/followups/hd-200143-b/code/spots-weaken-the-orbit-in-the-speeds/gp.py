# the entry's own model comparison, with the spin of the star allowed as noise, and with the 2016 spectrum
import sys,json,math; sys.path.insert(0,'zen/HD200143/code')
import numpy as np, pandas as pd, orbit_fit as F
from scipy.optimize import minimize
SPIN=float(open('spin.val').read())
def rows(src,with16):
    S=F.data('all'); t,v,e,b=S['tv'].copy(),S['yv'].copy(),S['ev'].copy(),S['bis'].copy()
    R=json.load(open('rvs.json')); m=np.array([r['mjd'] for r in R]); 
    if src=='own':
        for i,x in enumerate(t): j=abs(m-(x+F.JD0-2400000.5)).argmin(); v[i],e[i]=R[j]['rv'],R[j]['err']
    if with16:   # new fibres: +15 +- 5 m/s for Sun-like stars
        shift=np.mean([S['yv'][i]-R[abs(m-(x+F.JD0-2400000.5)).argmin()]['rv'] for i,x in enumerate(S['tv'])]) if src!='own' else 0
        t,v,e,b=np.r_[t,R[-1]['mjd']+2400000.5-F.JD0],np.r_[v,R[-1]['rv']-15+shift],np.r_[e,np.hypot(R[-1]['err'],5)],np.r_[b,0]
    return S,t,v,e,b
def cov(t,e,h):   # ln amplitude, ln decay time, ln white; spin period; shape .5
    a,l,w=np.exp(h[:3]); d=t[:,None]-t[None]; return a*a*np.exp(-d*d/(2*l*l)-np.sin(np.pi*d/h[3])**2/(2*.5**2))+np.diag(e**2+w*w)
def ll(r,X,C):
    L=np.linalg.cholesky(C); A=np.linalg.solve(L,X); y=np.linalg.solve(L,r); q=np.linalg.lstsq(A,y,rcond=None)[0]; return -.5*((y-A@q)**2).sum()-np.log(np.diag(L)).sum()-.5*len(r)*math.log(2*math.pi),q
def pen(h): return -.5*((h[3]-SPIN)/.5)**2-.5*((h[1]-math.log(25))/.5)**2-.5*((h[2]-math.log(2))/.5)**2
def white(h): return np.r_[-9.,0.,h,SPIN]
def poly(t,b,deg): x=(t-t.mean())/3000; return np.column_stack([x**k for k in range(deg+1)]+[b])
def hyper(f,gp):
    if not gp: 
        r=min((minimize(lambda h:-f(white(h[0])),[s],method='Nelder-Mead') for s in(1.,2.5)),key=lambda r:r.fun); return -r.fun,white(r.x[0])
    r=min((minimize(lambda h:1e9 if not(0<h[0]<4.5 and 1<h[1]<6 and -2<h[2]<3 and 3<h[3]<16) else -f(h)-pen(h),[a,math.log(25),math.log(2),SPIN],method='Nelder-Mead',options=dict(maxfev=400)) for a in(2.5,3.2)),key=lambda r:r.fun); return f(r.x),r.x
def run(a):
    src,with16,gp,drop=a; S,t,v,e,b=rows(src,with16); 
    if drop: k=~((t+F.JD0>2453800)&(t+F.JD0<2454000)); t,v,e,b=t[k],v[k],e[k],b[k]
    S=dict(S,tv=t); A2,A3=AST; n=len(S['t'])+2+len(t); O=np.column_stack([np.ones(len(t)),b]); res={}
    for d in(0,1,2): L,h=hyper(lambda h:ll(v,poly(t,b,d),cov(t,e,h))[0],gp); res[d]=-2*(A2+L)+(4+d)*math.log(n); H=h if d==1 else (H if d>1 else h)
    # orbits: draws of the entry made WITHOUT speeds (free of any speed model), then polished
    C=cov(t,e,H); D=DR; 
    def orb(q,C): Ea,N,vr,m=F.signal(q[:7],S); return ll(v-vr,O,C)
    lr=np.array([orb(q,C)[0] for q in D]); tot=L12+lr; w=np.exp(lr-lr.max()); w/=w.sum(); ess=1/(w**2).sum()
    best=None
    for q0 in [D[i] for i in np.argsort(-tot)[:4]]+SEED:
        for _ in range(4):
            f=lambda q:1e9 if not(.4<q[0]<3 and 0<q[1]<3 and 0<=q[2]<.95 and abs(q[4])<1) else -(gaia(np.r_[q,q0[7:]],S)+orb(q,C)[0])
            r=minimize(f,q0[:7],method='Nelder-Mead',options=dict(maxfev=500,initial_simplex=q0[:7]+np.vstack([np.zeros(7),np.diag([.02,.03,.04,.2,.06,.2,.2])]))); q0=np.r_[r.x,q0[7:]]
        L3,h=hyper(lambda h:orb(q0,cov(t,e,h))[0],gp); L=gaia(q0,S)+L3
        if best is None or L>best[0]: best=(L,q0,h)
    B=-2*best[0]+7*math.log(n); P,M=10**D[:,0],10**D[:,1]; o=np.argsort(M); pct=lambda x:[float(np.interp(p,np.cumsum(w[np.argsort(x)]),np.sort(x))) for p in(.025,.5,.975)]
    lw=[-2*hyper(lambda h:ll(v,poly(t,b,0),cov(t,e,h))[0],g)[0] for g in(False,True)]; return dict(gain_of_spots=round(lw[0]-lw[1],1),speeds=src,with2016=with16,spots=gp,no2006=drop,line=round(res[1]-B,1),quad=round(res[2]-B,1),const=round(res[0]-B,1),bestP=round(10**best[1][0],1),M=round(10**best[1][1],2),amp=round(float(np.exp(best[2][0])),1),white=round(float(np.exp(best[2][2])),1),decay=round(float(np.exp(best[2][1]))),spin=round(best[2][3],2),mass95=np.round(pct(M),1).tolist(),per95=np.round(pct(P),1).tolist(),below13=round(float(w[M<13].sum()),3),ess=round(ess))
CH={}
def gaia(q,S):
    k=tuple(q[7:11]); 
    if k not in CH: CH.clear(); CH[k]=F.noise(S,q[9],math.exp(q[10]),math.exp(q[7]))
    p=F.lnL(q,dict(S,yv=np.zeros(1),ev=np.ones(1),tv=np.zeros(1),iv=[],bis=None),CH[k],True); return p[0]+p[1]
def g1(q): return gaia(q,F.data('norv') if 0 else S0)
def a1(k): return F.ast(S0,k)
S0=F.data('all'); AST=L12=DR=None; SEED=[np.array(q) for q in json.load(open('zen/HD200143/data/best_fit_parameters.json')).values()]
if __name__=='__main__':
    from multiprocessing import Pool
    N=int(sys.argv[1]); dr=np.vstack([pd.read_csv(f'zen/HD200143/data/posterior_norv.csv',header=None).apply(pd.to_numeric,errors='coerce').dropna().values[:,:11]]); dr=dr[::max(1,len(dr)//N)]
    with Pool(8) as p: AST=p.map(a1,[2,3]); L12=np.array(p.map(g1,list(dr),chunksize=20))
    DR=dr; jobs=[(s,w,g,d) for s in('entry','own') for w in(False,True) for g in(False,True) for d in(False,)]+[('own',True,True,True),('entry',False,False,True)]
    with Pool(8) as p:
        O=[]
        for r in p.imap(run,jobs): O.append(r); print(json.dumps(r),flush=True)
    json.dump(O,open('gp.json','w'),indent=1)
