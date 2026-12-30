# likelihood of the entry with switches. run: g62.py SPEEDS(all|drop|own|none) COLOUR(cf|raw) UCAC(u|n) [procs]
import csv,json,sys,importlib.util,importlib.machinery,pathlib,numpy as np, orbit as O
from multiprocessing import Pool
from scipy.optimize import least_squares,minimize_scalar
SP,CF,UC=(sys.argv+['all','cf','n'])[1:4] if len(sys.argv)>3 else('all','cf','n')
L=importlib.machinery.SourceFileLoader('ev','ev/verify.txt'); V=importlib.util.module_from_spec(importlib.util.spec_from_loader('ev',L)); L.exec_module(V)
SJ=json.load(open('entry_summary.json')); A=V.load_gaia_csv(pathlib.Path('entry_gaia.csv')); R=V.load_rv_csv(pathlib.Path('entry_rv.csv')); PLX=43.39939283002636; MS=.41; MJ=V.MJUP_IN_MSUN
if SP=='own':
    for r,z in zip(R,json.load(open('rvs.json'))): r['rv_ms'],r['err_ms']=z['rv'],z['err']
if SP=='drop': R=[r for r in R if abs(r['bjd']-2455617.844)>.1]
g=lambda k:np.array([r[k] for r in A]); X=np.c_[g('s'),g('c'),g('pf'),g('dt_yr')*g('s'),g('dt_yr')*g('c')]
if CF=='cf': X=np.c_[X,g('cf')]
w,we,ta=g('w'),g('we'),g('t_rel')/365.25; gs,gc=g('s'),g('c')
U=json.load(open('ucac.json')); RA,DE=200.3943349398835,3.7651317614261615; TU=U['epoch']-2017.5
HU=np.zeros((2,X.shape[1])); HU[0,[0,2,3]]=1,U['fa'],TU; HU[1,[1,2,4]]=1,U['fd'],TU
yu=np.array([U['dx']+(U['ra2016']-RA)*3.6e6*np.cos(np.radians(DE)),U['dy']+(U['de2016']-DE)*3.6e6]); su=np.array(U['s'])
if UC=='u': X2=np.r_[X,HU]
else: X2=X
tr=np.array([r['bjd']-V.T_REF_JD_TDB for r in R])/365.25; rv=np.array([r['rv_ms'] for r in R]); re_=np.array([r['err_ms'] for r in R]); one=np.ones((len(R),1))
if SP=='none': re_=re_*0+1e6
def kep(t,P,ec,ph): return O.kepler(2*np.pi*((t/P-ph)%1),ec)
def sky(q,t):
    P,ec=np.exp(q[0]),q[1]; E=kep(t,P,ec,q[2]); x0,y0=np.cos(E)-ec,np.sqrt(1-ec*ec)*np.sin(E); x=x0*np.cos(q[3])-y0*np.sin(q[3]); y=x0*np.sin(q[3])+y0*np.cos(q[3]); ci=np.cos(q[5]); return np.sin(q[4])*x+np.cos(q[4])*ci*y,np.cos(q[4])*x-np.sin(q[4])*ci*y
def vel(q,t):
    P,ec=np.exp(q[0]),q[1]; E=kep(t,P,ec,q[2]); nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2)); m=np.exp(q[6]); K=28.4329*m*np.sin(q[5])*P**(-1/3)*(MS+m*MJ)**(-2/3)/np.sqrt(1-ec*ec); return K*(np.cos(nu+q[3])+ec*np.cos(q[3]))
def a0(q): m=np.exp(q[6])*MJ; return (np.exp(2*q[0])*(MS+m))**(1/3)*m/(MS+m)*PLX
def parts(q,j,full=False):
    a=a0(q); x,n=sky(q,ta); y=w-a*(gs*x+gc*n); s=np.hypot(we,j['G'])
    if UC=='u': x,n=sky(q,np.array([TU])); y=np.r_[y,yu-a*np.array([x[0],n[0]])]; s=np.r_[s,su]
    M=X2/s[:,None]; y=y/s; p=np.linalg.lstsq(M,y,rcond=None)[0]; r1=y-M@p; sr=np.hypot(re_,j['H']); z=(rv-vel(q,tr)); c=(z/sr**2).sum()/(1/sr**2).sum(); r2=(z-c)/sr
    l=2*np.log(s).sum()+2*np.log(sr).sum()+np.log(2*np.pi)*(len(s)+len(sr)); return (r1,r2,l,p,c)
def m2(q,j): a=parts(q,j); return (a[0]**2).sum()+(a[1]**2).sum()+a[2]
def ls(q,j,L0,em,n):
    lo=[0,-9,-40,-40,-20,-3]; hi=[em,9,40,40,20,7]; y=np.array(q[1:]); y[0]=min(max(y[0],1e-3),em-1e-3); y[5]=min(y[5],6.9); f=lambda z:np.concatenate(parts(np.r_[L0,z],j)[:2]); return least_squares(f,y,bounds=(lo,hi),x_scale=[.05,.05,.2,.2,.2,.2],max_nfev=n)
def go(q,P,em,its=6):
    j=dict(G=.035,H=3. if SP!='all' else 10.); L0=np.log(P); last=1e9
    for it in range(its):
        r=ls(q,j,L0,em,60); q=np.r_[L0,r.x]
        for n,b in(('G',(.0001,.3)),('H',(.05,40))):
            def f(x): z=dict(j); z[n]=x; return m2(q,z)
            j[n]=float(minimize_scalar(f,bounds=b,method='bounded').x)
        c=m2(q,j)
        if last-c<.03: break
        last=c
    return float(c),q.tolist(),dict(j)
def rand(a):
    P,seed=a; h=np.random.default_rng(seed); L0=np.log(P); j=dict(G=.05,H=4. if SP!='all' else 10.); B=[]
    for _ in range(10):
        q=np.r_[L0,h.uniform(0,.9),h.uniform(0,1),h.uniform(0,6.28,2),np.arccos(h.uniform(-1,1)),np.log(h.uniform(3,40)*(P/40)**.7)]
        try: r=ls(q,j,L0,.95,35); B.append((r.cost,np.r_[L0,r.x].tolist()))
        except Exception: pass
    B.sort(key=lambda t:t[0]); return P,[b[1] for b in B[:2]]
def pol(a):
    P,em,Q=a; b=None
    for q in Q:
        q=np.array(q,float); q[2]-=round(q[2]); d=np.log(P)-q[0]; q2=q.copy(); q2[6]+=.7*d
        for z in((q,q2) if abs(d)>.01 else(q,)):
            try: r=go(z,P,em)
            except Exception: continue
            if b is None or r[0]<b[0]: b=r
    return P,em,b
pub=lambda s:[np.log(s['P_yr']),s['e'],s['Tp_rel_d']/s['P_d'],np.radians(s['om_deg']),np.radians(s['Om_deg']),np.radians(s['inc_deg']),np.log(s['m2_mj'])]
G=[8,10,12,14,16,18,20,22,25,30,40,55,80,120,160,200,300]; EM=(.45,.75,.95)
if __name__=='__main__':
    NP=int(sys.argv[4]) if len(sys.argv)>4 else 9; S0=SJ['solutions']['cf_e45' if CF=='cf' else 'raw_e75']
    if SP=='all' and UC=='n': print('check: entry %.2f, our version %.2f'%(-2*S0['logL_tot'],m2(np.array(pub(S0)),dict(G=S0['jit_a_mas'],H=S0['jits_r_ms']['HARPS03']))))
    pool={P:[pub(s) for s in SJ['solutions'].values()] for P in G}; o={}
    with Pool(NP) as p:
        for P,B in p.imap_unordered(rand,[(P,k) for P in G for k in range(4)],chunksize=1): pool[P]+=B
        for rd in range(3):
            js=[]
            for i,P in enumerate(G):
                for em in EM:
                    Q=pool[P] if rd==0 else [o[k][1] for k in o if k[0] in G[max(0,i-1):i+2] and k!=(P,em)]
                    js.append((P,em,Q))
            for P,em,b in p.imap_unordered(pol,js,chunksize=1):
                if b and ((P,em) not in o or b[0]<o[P,em][0]): o[P,em]=b
    m={em:min(o[P,em][0] for P in G) for em in EM}; print(SP,CF,UC,len(R),'speeds, best',{k:round(v,2) for k,v in m.items()})
    for P in G: print('%4d '%P,' | '.join('%5.1f e%.2f m%6.2f i%4.0f'%(o[P,em][0]-m[em],o[P,em][1][1],np.exp(o[P,em][1][6]),np.degrees(np.arccos(np.cos(o[P,em][1][5])))) for em in EM),{k:round(v,3) for k,v in o[P,.95][2].items()})
    for em in EM: k=[P for P in G if o[P,em][0]-m[em]<=4]; mm=[np.exp(o[P,em][1][6]) for P in k]; print('e<%.2f range (<=4): P %g-%g, mass %.1f-%.1f'%(em,min(k),max(k),min(mm),max(mm)))
    json.dump([[P,em,*o[P,em]] for P,em in o],open('g62_%s_%s_%s.json'%(SP,CF,UC),'w'),default=float)
