# the entry's own likelihood, its own data files, with a finer list of periods and more starting points. run: like.py full|clean|harps
import csv,json,sys,importlib.util,importlib.machinery,pathlib,numpy as np, prof as F
from multiprocessing import Pool
from scipy.optimize import least_squares,minimize_scalar
MODE=sys.argv[1] if len(sys.argv)>1 else 'full'
L=importlib.machinery.SourceFileLoader('ev','ev/verify.txt'); V=importlib.util.module_from_spec(importlib.util.spec_from_loader('ev',L)); L.exec_module(V)
SJ=json.load(open('entry_summary.json')); A=V.load_gaia_csv(pathlib.Path('entry_gaia_transit_astrometry.csv')); R=V.load_rv_csv(pathlib.Path('entry_radial_velocities.csv'))
R=[r for r in R if (r['used_primary'] if MODE=='full' else r['note']=='' if MODE in('clean','own') else r['inst']=='HARPS03')]
if MODE=='own':   # same as clean, but with our own HARPS speeds
    Z=json.load(open('rvs.json')); H=[r for r in R if r['inst']=='HARPS03']
    for r,z in zip(H,Z): r['rv_ms'],r['err_ms']=z['rv'],z['err']
hgp=SJ['hg_pm']; PLX=29.631544386307436; MS=1.12; MJ=V.MJUP_IN_MSUN
g=lambda k:np.array([r[k] for r in A]); X=np.c_[g('s'),g('c'),g('pf'),g('dt_yr')*g('s'),g('dt_yr')*g('c')]; X2=np.r_[X,[[0,0,0,1,0],[0,0,0,0,1]]]; w,we,ta=g('w'),g('we'),g('t_rel')/365.25; hy=np.array([hgp['pmra'],hgp['pmdec']]); he=np.array([hgp['e_pmra'],hgp['e_pmdec']])
tr=np.array([r['bjd']-V.T_REF_JD_TDB for r in R])/365.25; rv=np.array([r['rv_ms'] for r in R]); re_=np.array([r['err_ms'] for r in R]); ins=np.array([r['inst'] for r in R]); U=sorted(set(ins)); O_=np.array([[i==u for u in U] for i in ins],float); th,tg=np.array(V.T_HIP_GRID)/365.25,np.array(V.T_G3_GRID)/365.25
def raw(q):
    m=np.exp(q[6]); P=np.exp(q[0]); a0=(P*P*(MS+m*MJ))**(1/3)*(m*MJ)/(MS+m*MJ)*PLX; x,n=F.sky(q,ta); a=F.sky(q,tg); b=F.sky(q,th)
    return np.r_[w-a0*(g_s*x+g_c*n),hy-a0*np.array([a[0].mean()-b[0].mean(),a[1].mean()-b[1].mean()])/V.DT_HG_YR],rv-F.vel(q,tr)
g_s,g_c=g('s'),g('c')
def white(q,j):
    a,b=raw(q); sa=np.r_[np.hypot(we,j['G']),he]; sr=np.hypot(re_,[j[i] for i in ins]); o=[]
    for y,M,s in((a,X2,sa),(b,O_,sr)): y=y/s; M=M/s[:,None]; o.append(y-M@np.linalg.lstsq(M,y,rcond=None)[0])
    return np.concatenate(o),2*np.log(sa).sum()+2*np.log(sr).sum()+np.log(2*np.pi)*(len(sa)+len(sr))
def m2(q,j): r,l=white(q,j); return (r**2).sum()+l
def go(q,j,P,em):
    lo=[0,-9,-30,-30,-15,-3]; hi=[em,9,30,30,15,7]; L0=np.log(P); y=np.array(q[1:]); y[0]=min(y[0],em-1e-3); y[5]+=.7*(L0-q[0]); last=1e9
    for it in range(7):
        r=least_squares(lambda z:white(np.r_[L0,z],j)[0],y,bounds=(lo,hi),x_scale=[.05,.05,.2,.2,.2,.2],max_nfev=50); y=r.x; q=np.r_[L0,y]
        for n in j:
            def f(x): z=dict(j); z[n]=x; return m2(q,z)
            j[n]=float(minimize_scalar(f,bounds=(.0001,.3) if n=='G' else (.1,30),method='bounded').x)
        c=m2(q,j)
        if last-c<.03: break
        last=c
    return c,q.tolist(),dict(j)
def pub(s,P=None): return [np.log(s['P_yr']),s['e'],s['Tp_rel_d']/s['P_d'],np.radians(s['om_deg']),np.radians(s['Om_deg']),np.radians(s['inc_deg']),np.log(s['m2_mj'])]
D={}
for s in('entry','own'): D.update({(s,a,b):q for a,b,c,q in json.load(open('prof2_%s.json'%s))})
def job(a):
    P,em=a; st=sorted(D,key=lambda k:abs(np.log(k[1]/P)))[:12]; Q=[D[k] for k in st]+[pub(s) for s in SJ['solutions'].values()]; b=None
    for q in Q:
        q=list(q); q[2]-=round(q[2])
        try: r=go(q,dict({u:{'HARPS03':2.2,'COR98':9,'COR07':6,'COR14':3}[u] for u in U},G=.02),P,em)
        except Exception: continue
        if b is None or r[0]<b[0]: b=r
    return P,em,*b
def sol(q,j): return dict(P_yr=float(np.exp(q[0])),P_d=float(np.exp(q[0])*365.25),Tp_rel_d=float(q[2]*np.exp(q[0])*365.25),e=float(q[1]),om_deg=float(np.degrees(q[3])),Om_deg=float(np.degrees(q[4])),inc_deg=float(np.degrees(q[5])),m2_mj=float(np.exp(q[6])),plx_use_mas=PLX,jit_a_mas=j['G'],jits_r_ms={u:j[u] for u in U},include_cf=False)
if __name__=='__main__':
    nm={'full':['full_hg_e45','full_hg_e75'],'clean':['clean45_hg_e45'],'harps':['harps_only_hg_e45'],'own':[]}[MODE]
    for n in nm: s=SJ['solutions'][n]; print('check: entry orbit',n,'-2lnL entry %.2f, our version %.2f'%(-2*s['logL_tot'],m2(np.array(pub(s)),dict(s['jits_r_ms'],G=s['jit_a_mas']))))
    G=[12,12.5,13,13.5,14,15,16,18,20,25,32,42,55,60,80,100]
    with Pool(3) as p: o=p.map(job,[(P,em) for P in G for em in(.45,.75,.95)],chunksize=1)
    o={(r[0],r[1]):r for r in o}; m={em:min(o[P,em][2] for P in G) for em in(.45,.75,.95)}; print(MODE,len(R),'speeds; best -2lnL',{k:round(float(v),2) for k,v in m.items()})
    for P in G: print('%5.1f '%P,' | '.join('%5.1f e%.2f m%5.2f i%4.0f'%(o[P,em][2]-m[em],o[P,em][3][1],np.exp(o[P,em][3][6]),np.degrees(np.arccos(np.cos(o[P,em][3][5])))) for em in m),{k:round(v,3) for k,v in o[P,.75][4].items()})
    for em in(.45,.75):
        P=min(G,key=lambda P:o[P,em][2]); r=o[P,em]; z=V.evaluate_solution(A,R,MS,hgp,sol(np.array(r[3]),r[4])); print("entry's own evaluate_solution on our best orbit, e<%.2f, P %.1f:"%(em,P),{k:round(z[k],2) for k in('2dLL_tot','dBIC_tot','2dLL_dr4_vs_5p','chi2_hg','d2LL_node_all','K_ms')})
    json.dump(list(o.values()),open('like_%s.json'%MODE,'w'),default=float)
