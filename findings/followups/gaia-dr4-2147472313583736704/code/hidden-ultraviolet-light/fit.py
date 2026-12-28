"""Joint fit of the entry's own Gaia DR4 passes and speeds: how well is the weight of the unseen side known?"""
import numpy as np,pandas as pd,sys,json,time,multiprocessing as mp
from scipy.optimize import least_squares
IN='../../../../code/gaia-dr4-2147472313583736704/'
A=pd.read_csv(f'{IN}epoch_al.csv');R=pd.read_csv(f'{IN}epoch_rv.csv');TR=2017.5
ta=A.epoch_yr.values;s,c=np.sin(A.scan_angle_rad.values),np.cos(A.scan_angle_rad.values);pf=A.parallax_factor.values;ya=A.pos_al_mas.values;ea=A.pos_al_err_cal_mas.values
tr=R.epoch_yr.values;yr=R.rv_kms.values;sv=R.survey.str[:4].values
ZP=-0.0541   # parallax offset of Gaia DR4 for this star; q[6] is the corrected parallax
CFG=dict(aj=.0,rj=.12,gz=1.0,plx=(.5426-ZP,.05),drop=())
def orb(q,m1,t):
    lP,k,h,tp,ci,Om=q[:6];P=np.exp(lP);e=np.hypot(k,h);w=np.arctan2(h,k);M=2*np.pi*(t-tp)/P;M=np.mod(M+np.pi,2*np.pi)-np.pi;E=M+.85*e*np.sign(np.sin(M))
    for _ in range(12):E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-1,1)
    return P,e,w,E,ci,Om
def star(q,m1,m2,t):   # au east, north and km/s of the visible star
    P,e,w,E,ci,Om=orb(q,m1,t);a=((m1+m2)*P*P)**(1/3)*m2/(m1+m2);x=a*(np.cos(E)-e);y=a*np.sqrt(1-e*e)*np.sin(E);X=x*np.cos(w)-y*np.sin(w);Y=x*np.sin(w)+y*np.cos(w)
    f=2*np.pi/P*a*4.74047/(1-e*np.cos(E));rv=(-f*np.sin(E)*np.sin(w)+f*np.sqrt(1-e*e)*np.cos(E)*np.cos(w))*np.sqrt(max(0,1-ci*ci))
    return X*np.sin(Om)+Y*np.cos(Om)*ci,X*np.cos(Om)-Y*np.sin(Om)*ci,rv
def resid(q,m1,m2,C,full=False):
    ta,s,c,pf,ya,ea,tr,yr,sv,re=C.get('data') or (globals()['ta'],globals()['s'],globals()['c'],globals()['pf'],globals()['ya'],globals()['ea'],globals()['tr'],globals()['yr'],globals()['sv'],R.rv_err_kms.values)
    P,e=np.exp(q[0]),np.hypot(q[1],q[2])
    if np.exp(q[0])>C.get('pmax',1e9) or e>.96 or abs(q[4])>1 or q[0]>7 or q[0]<1.3 or not .3<q[6]<.8:return np.full(len(ta)+len(tr)+3,1e2)
    E,N,_=star(q,m1,m2,ta);pl=q[6];W=1/np.hypot(ea,C['aj']);y=(ya-pl*(E*s+N*c)-(pl+ZP)*pf)*W;M=np.c_[s,c,s*(ta-TR),c*(ta-TR)]*W[:,None];z=np.linalg.lstsq(M,y,rcond=None)[0];ra=y-M@z
    use=np.array([v not in C['drop'] for v in sv]);er=np.where(sv=='GAIA',re,np.hypot(re,C['rj']));v=star(q,m1,m2,tr)[2];w=use/er
    for y0 in C.get('noyr',()):w=w*(np.abs(tr-y0)>.4)
    G=np.c_[np.ones(len(tr)),sv=='GAIA',tr>2022]*w[:,None];y2=(yr-v)*w;G2=np.r_[G,[[0,1/C['gz'],0],[0,0,1/C.get('dz',1e-4)]]];z2=np.linalg.lstsq(G2,np.r_[y2,0,0],rcond=None)[0];rr=(np.r_[y2,0,0]-G2@z2)
    o=np.r_[ra,rr,(pl-C['plx'][0])/C['plx'][1]]
    return (o,z,z2) if full else o
def one(a):
    m1,m2,seed,C=a;g=np.random.default_rng(seed);b=(1e9,None)
    for _ in range(10):
        P=np.exp(g.uniform(np.log(6),np.log(250)));e=g.uniform(0,.85);w=g.uniform(0,6.283);x=np.array([np.log(P),e*np.cos(w),e*np.sin(w),2018+g.uniform(-.5,.5)*min(P,70),g.uniform(-1,1),g.uniform(0,6.283),C['plx'][0]])
        try:r=least_squares(resid,x,args=(m1,m2,C),x_scale=[.1,.05,.05,.5,.1,.1,.03],diff_step=1e-5,max_nfev=80)
        except Exception:continue
        if 2*r.cost<b[0]:b=(2*r.cost,r.x)
    return m1,m2,b[0],b[1]
MS=np.array([.6,.9,1.2,1.5,1.75,2.,2.4,2.8,3.3,4,5,6.5,8.5,10.5,13,17,22,30,45])
def profile(po,m1=1.07,C=CFG,ns=3):
    r=po.map(one,[(m1,m,s_,C) for m in MS for s_ in range(ns)],chunksize=1);return [min((x for x in r if x[1]==m),key=lambda x:x[2]) for m in MS]
MS=np.array([.7,.85,1.,1.2,1.4,1.55,1.75,1.95,2.1,2.41,2.8,3.3,4,5,7,10,15])
def show(r,C):
    c0=min(x[2] for x in r)
    for m1,m,c,q in r:
        o,z,z2=resid(q,m1,m,C,True);n=len(ta) if 'data' not in C else len(C['data'][0]);v=star(q,m1,m,np.array([2024.,2027.]))[2]+z2[0]
        print('m2 %.2f extra %.1f chi2 %.1f (passes %.1f/%d, speeds %.1f/%d) P %.1f e %.2f tp %.1f tilt %.0f plx %.3f | speed 2024 %.1f 2027 %.1f'%(m,c-c0,c,(o[:n]**2).sum(),n,(o[n:n+34]**2).sum(),len(tr),np.exp(q[0]),np.hypot(q[1],q[2]),q[3],np.degrees(np.arccos(q[4])),q[6],*v),flush=True)
def lim(r,d):
    m=np.log([x[1] for x in r]);c=np.array([x[2] for x in r]);c=c-c.min();g=np.linspace(m[0],m[-1],3000);f=np.interp(g,m,c);k=np.exp(g[f<d]);return k[0],k[-1]
if __name__=='__main__':
    t0=time.time()
    with mp.Pool(8) as po:
        r=profile(po,ns=2);show(r,CFG);print('95%% %.2f to %.2f; 99.7%% %.2f to %.2f'%(*lim(r,3.84),*lim(r,8.8)),round(time.time()-t0))
