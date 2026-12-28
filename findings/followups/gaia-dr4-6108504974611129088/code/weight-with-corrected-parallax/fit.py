"""Joint fit of the entry's own Gaia DR4 passes and speeds for each weight of a dark unseen side. usage: fit.py star part"""
import numpy as np,pandas as pd,sys,time,os,multiprocessing as mp
from scipy.optimize import least_squares
TR=2017.5;H=os.path.dirname(os.path.abspath(__file__))
ST={'6108':dict(al='epoch_al.csv',rv='epoch_rv.csv',d='gaia-dr4-6108504974611129088',b=-.0632,p=.2117,m1=.922,P=(3.8,5.2),dr3=.2122),
    '1806':dict(al='lead_1806_al.csv',rv='lead_1806_rv.csv',d='gaia-dr4-dark-compact-tier-a-11',b=-.0493,p=.5543,m1=1.24,P=(4.3,5.8),dr3=.7805)}
def load(k):
    c=ST[k];d=next(x for x in(f'{H}/../../../../code/{c["d"]}/',f'{H}/{c["d"]}/') if os.path.exists(x+c['al']));A=pd.read_csv(d+c['al']);R=pd.read_csv(d+c['rv'])
    th=A.scan_angle_rad.values;return dict(ta=A.epoch_yr.values,s=np.sin(th),c=np.cos(th),pf=A.parallax_factor.values,ya=A.pos_al_mas.values,ea=A.pos_al_err_cal_mas.values,tr=R.epoch_yr.values,yr=R.rv_kms.values,er=R.rv_err_kms.values)
def star(q,m1,m2,t):   # au east, north and km/s of the giant
    P,k,h,tp,ci,Om=q[:6];e=np.hypot(k,h);w=np.arctan2(h,k);M=np.mod(2*np.pi*(t-tp)/P+np.pi,2*np.pi)-np.pi;E=M+.85*e*np.sign(np.sin(M))
    for _ in range(12):E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-1,1)
    a=((m1+m2)*P*P)**(1/3)*m2/(m1+m2);x=a*(np.cos(E)-e);y=a*np.sqrt(1-e*e)*np.sin(E);X=x*np.cos(w)-y*np.sin(w);Y=x*np.sin(w)+y*np.cos(w)
    f=2*np.pi/P*a*4.74047/(1-e*np.cos(E));rv=(-f*np.sin(E)*np.sin(w)+f*np.sqrt(1-e*e)*np.cos(E)*np.cos(w))*np.sqrt(max(0,1-ci*ci))
    return X*np.sin(Om)+Y*np.cos(Om)*ci,X*np.cos(Om)-Y*np.sin(Om)*ci,rv
def model(q,m1,m2,D,C):   # shrink: photocentre / giant orbit (1 = dark)
    E,N,v=star(q,m1,m2,D['ta']);pl=q[6];return (pl-C['b'])*C.get('shrink',1.)*(E*D['s']+N*D['c'])+pl*D['pf']   # pl is the raw parallax, pl-b the true one
def resid(q,m1,m2,D,C,full=False):
    n=len(D['ta'])+len(D['tr'])+1
    if np.hypot(q[1],q[2])>.93 or abs(q[4])>1 or not C['P'][0]<q[0]<C['P'][1] or q[6]-C['b']<.05:return np.full(n,1e2)
    W=1/np.hypot(D['ea'],C.get('aj',0));t=D['ta']-TR;M=np.c_[D['s'],D['c'],D['s']*t,D['c']*t]*W[:,None];y=(D['ya']-model(q,m1,m2,D,C))*W;z=np.linalg.lstsq(M,y,rcond=None)[0];ra=y-M@z
    v=star(q,m1,m2,D['tr'])[2];w=C.get('rv',1.)/np.hypot(D['er'],C.get('rj',0));g=np.sum(w*w*(D['yr']-v))/np.sum(w*w) if C.get('rv',1.)>0 else 0
    o=np.r_[ra,(D['yr']-v-g)*w,(q[6]-C['p0'])/.1];return (o,z,g) if full else o
XS=[.05,.05,.05,.1,.1,.1,.02]
def one(a):
    m1,m2,seed,D,C=a;g=np.random.default_rng(seed);b=(1e9,None)
    for _ in range(C.get('n',8)):
        P=g.uniform(C['P'][0]+.2,C['P'][1]-.2);e=g.uniform(0,.75);w=g.uniform(0,6.283);x=np.array([P,e*np.cos(w),e*np.sin(w),2017.5+g.uniform(-.5,.5)*P,g.uniform(-.95,.95),g.uniform(0,6.283),C['p0']])
        r=least_squares(resid,x,args=(m1,m2,D,C),x_scale=XS,diff_step=1e-5,max_nfev=80)
        if 2*r.cost<b[0]:b=(2*r.cost,r.x)
    return m1,m2,b[0],b[1]
MS=np.array([.8,1.,1.2,1.4,1.55,1.7,1.85,2.,2.13,2.3,2.5,2.84,3.2,3.7,4.5,6.])
def cfg(k,**x):c=ST[k];return {**dict(b=c['b'],p0=c['p'],P=c['P']),**x}
def lim(ms,c,d):
    c=np.array(c)-min(c);g=np.linspace(np.log(ms[0]),np.log(ms[-1]),4000);f=np.interp(g,np.log(ms),c);k=np.exp(g[f<d]);return k[0],k[-1]
def prof(po,k,m1,C,ms=MS,ns=2):
    D=load(k);r=po.map(one,[(m1,m,s,D,C) for m in ms for s in range(ns)],chunksize=1);return [min((x for x in r if x[1]==m),key=lambda x:x[2]) for m in ms]
if __name__=='__main__':
    k,part=sys.argv[1:3];t0=time.time();c=ST[k];V={'a':(('offset of Gaia DR4',c['m1'],{}),('raw parallax',c['m1'],dict(b=0.))),
     'b':(('speeds not used',c['m1'],dict(rv=0)),('extra error 0.03 mas',c['m1'],dict(aj=.03)),('offset -0.03',c['m1'],dict(b=-.03)),('companion gives 5% of the light',c['m1'],dict(light=.05))),
     'c':tuple((f'giant {m}',m,{}) for m in((.8,1.04,1.28,1.37) if k=='6108' else (1.0,1.12,1.34,1.44)))}[part]
    with mp.Pool(4) as po:
        for nm,m1,x in V:
            x=dict(x);l=x.pop('light',0);C=cfg(k,**x)
            if l:
                r=[]
                D=load(k);J=[(m1,m,s,D,{**C,'shrink':1-(l/(1+l))*(m1+m)/m}) for m in MS for s in range(2)];R=po.map(one,J,chunksize=1);r=[min((z for z in R if z[1]==m),key=lambda z:z[2]) for m in MS]
            else:r=prof(po,k,m1,C)
            cc=[z[2] for z in r];c0=min(cc);print(k,'%-32s giant %.2f best chi2 %.1f at %.2f; 90%% range %.2f to %.2f; 95%% %.2f to %.2f; 99.7%% %.2f to %.2f'%(nm,m1,c0,MS[int(np.argmin(cc))],*lim(MS,cc,2.71),*lim(MS,cc,3.84),*lim(MS,cc,8.8)),'| cost',{float(z[1]):round(z[2]-c0,1) for z in r})
            if part=='a':
                D=load(k)
                for z in r:
                    if z[1] in(1.7,1.85,2.,2.13,2.84):
                        o,_,g=resid(z[3],m1,z[1],D,C,True);n=len(D['ta']);q=z[3];print('   m2 %.2f passes %.1f/%d speeds %.1f/%d P %.3f e %.3f tilt %.1f parallax raw %.4f corrected %.4f'%(z[1],(o[:n]**2).sum(),n,(o[n:-1]**2).sum(),len(D['tr']),q[0],np.hypot(q[1],q[2]),np.degrees(np.arccos(q[4])),q[6],q[6]-C['b']))
            print('  ',round(time.time()-t0),'s',flush=True)
