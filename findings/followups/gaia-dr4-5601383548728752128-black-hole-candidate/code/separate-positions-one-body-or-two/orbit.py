"""How heavy is the unseen body beside Gaia DR4 5601383548728752128? One Kepler orbit for the single Gaia DR4 passes, the single Gaia speeds and older places.
Six nonlinear orbit terms; place, motion, parallax and system speed are solved exactly. The listed Gaia DR4 parallax offset (-0.0643 mas) is applied. About 4 minutes on 2 cores."""
import os
for k in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import csv,json,sys,time,warnings,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator
warnings.filterwarnings('ignore');H=os.path.dirname(os.path.abspath(__file__));BIAS=.0643
rd=lambda f:list(csv.DictReader(open(f'{H}/{f}')))
g=np.array([[float(v) for v in r.values()] for r in rd('gaia_passes.csv')]);mk=lambda a:dict(zip(('y','w','e','s','c','pf'),a.T[:6]));KEEP=mk(g);DROP=mk(g[g[:,6]==0])
v=np.array([[float(x) for x in r.values()] for r in rd('gaia_speeds.csv')]);RV=dict(t=v[:,0],v=v[:,1],e=v[:,2])
OLD={}
for r in rd('old_positions.csv'):OLD.setdefault(r['group'],[]).append([float(r[k]) for k in('time_yr','east_mas','north_mas','error_east_mas','error_north_mas')])
ST={float(r['weight_suns']):[float(x) for x in list(r.values())[1:]] for r in rd('starts.csv')}
MS=[.7,.9,1.1,1.4,1.7,2,2.3,2.8,3.5,4.2,5,5.7,6.5,7.3,8,9,10,12,14,17,21,26,33,45]
def shape(p,t,M1,M2):
    """east, north (AU) and speed (km/s) of the visible star; p = ln P, logit e, closest approach, omega, atanh cos i, node"""
    P=np.exp(p[0]);e=min(1/(1+np.exp(-p[1])),.9999);M=np.mod(2*np.pi*(t-p[2])/P+np.pi,2*np.pi)-np.pi;E=np.where(abs(M)<1e-14,0,np.sign(M))*np.pi if e>.8 else M+e*np.sin(M)
    for _ in range(100):
        d=(E-e*np.sin(E)-M)/(1-e*np.cos(E));E=E-d
        if abs(d).max()<1e-11:break
    a=M2*(P/(M1+M2))**(2/3);X=a*(np.cos(E)-e);Y=a*np.sqrt(1-e*e)*np.sin(E);co,so,cO,sO,ci=np.cos(p[3]),np.sin(p[3]),np.cos(p[5]),np.sin(p[5]),np.tanh(p[4])
    return (co*sO+so*cO*ci)*X+(-so*sO+co*cO*ci)*Y,(co*cO-so*sO*ci)*X+(-so*cO-co*sO*ci)*Y,4.740470*np.sqrt(1-ci*ci)*2*np.pi*a/P/(1-e*np.cos(E))*(-so*np.sin(E)+co*np.sqrt(1-e*e)*np.cos(E))
def model(p,M1,M2,O,D=DROP,bias=BIAS,shared=0.,speeds=1.,ext=None,full=False):
    ea,n,_=shape(p,D['y'],M1,M2);sh=ea*D['s']+n*D['c'];O=np.asarray(O,float).reshape(-1,5);t,vv,ve=RV['t'],RV['v'],RV['e']*speeds
    if ext:t,vv,ve=np.r_[t,ext[0]],np.r_[vv,ext[1]],np.r_[ve,ext[2]]
    na,nv,no=len(ea),len(t),len(O);nl=8 if shared else 6;A=np.zeros((na+nv+2*no+nl-6,nl));b=np.zeros(len(A))
    A[:na,:5]=np.column_stack([D['s'],D['c'],D['y']*D['s'],D['y']*D['c'],D['pf']+sh])/D['e'][:,None];b[:na]=(D['w']-bias*sh)/D['e'];A[na:na+nv,5]=1/ve;b[na:na+nv]=(vv-shape(p,t,M1,M2)[2])/ve
    if no:
        T=O[:,0];ea,n,_=shape(p,T,M1,M2);i=na+nv;j=i+no
        A[i:j,0]=1/O[:,3];A[i:j,2]=T/O[:,3];A[i:j,4]=ea/O[:,3];b[i:j]=(O[:,1]-bias*ea)/O[:,3];A[j:j+no,1]=1/O[:,4];A[j:j+no,3]=T/O[:,4];A[j:j+no,4]=n/O[:,4];b[j:j+no]=(O[:,2]-bias*n)/O[:,4]
        if shared:A[i:i+3,6]=1/O[:3,3];A[j:j+3,7]=1/O[:3,4];A[-2,6]=A[-1,7]=1/shared   # one common unknown error of the first three rows (24-inch)
    q=np.linalg.lstsq(A,b,rcond=None)[0];r=b-A@q;return (r,q) if full else r
wall=lambda p:[max(0,p[0]-np.log(2000))*30,max(0,p[1]-5.3)*30,max(0,np.log(4.5)-p[0])*30]
def lib(m):
    """Gaia-only orbits of weight m for 200 fixed periods, 4.6 to 1990 years: starting points"""
    p0=ST[min(ST,key=lambda x:abs(np.log(x/m)))];G=np.log(np.geomspace(4.6,1990,200));k0=int(np.argmin(abs(G-p0[0])));o=[]
    for K in(range(k0,200),range(k0-1,-1,-1)):
        x=np.array(p0[1:])
        for k in K:
            f=lambda q:np.r_[model(np.r_[G[k],q],.95,m,[],bias=0.),max(0,q[0]-5.3)*30]
            try:r=least_squares(f,x,method='lm',x_scale=[.3,.5,.3,.3,.3],max_nfev=250)
            except Exception:break
            if 2*r.cost>1500:break
            x=r.x;o.append(np.r_[G[k],x])
    return m,o
def fit(a):
    m,M1,S,O,kw,n=a;c=[float((model(x,M1,m,O,**kw)**2).sum()) for x in S];b=None
    for i in np.argsort(c)[:n]:
        try:r=least_squares(lambda p:np.r_[model(p,M1,m,O,**kw),wall(p)],S[i],method='lm',x_scale=[.05,.3,.5,.3,.3,.3],max_nfev=400)
        except Exception:continue
        if b is None or r.cost<b.cost:b=r
    r,q=model(b.x,M1,m,O,full=True,**kw);return float(r@r),b.x,q,float(q[5]+shape(b.x,np.array([9.55,1.]),M1,m)[2][0])
def profile(pool,LIB,O,M1=.95,**kw):
    r=pool.map(fit,[(m,M1,LIB[m],O,kw,10) for m in MS],1)
    for _ in range(2):r=[min(a,b,key=lambda z:z[0]) for a,b in zip(r,pool.map(fit,[(m,M1,[z[1] for z in r[max(0,k-2):k+3]],O,kw,5) for k,m in enumerate(MS)],1))]
    return r
def limits(x,cut):
    f=PchipInterpolator(np.log(MS),x);z=np.linspace(np.log(MS[0]),np.log(MS[-1]),20001);y=f(z);y-=y.min();i=np.where(y<cut)[0];return [None if i[0]==0 else round(float(np.exp(z[i[0]])),2),None if i[-1]==20000 else round(float(np.exp(z[i[-1]])),1)]
if __name__=='__main__':
    t0=time.time();RES={}
    A,B,S=OLD['harvard24'],OLD['harvard8_10'],OLD['survey1999'];x2=lambda O:[r[:3]+[2*r[3],2*r[4]] for r in O]
    with Pool() as pool:
        LIB=dict(pool.map(lib,MS,1));print('start orbits ready',round(time.time()-t0),'s',flush=True)
        def run(name,O,**kw):
            r=profile(pool,LIB,O,**kw);x=np.array([z[0] for z in r]);i=int(x.argmin());d=x-x.min();z=r[i]
            RES[name]=dict(chi2=round(x[i],1),best_weight=MS[i],range95=limits(x,3.8415),range997=limits(x,8.8075),period_yr=round(float(np.exp(z[1][0])),1),eccentricity=round(float(1/(1+np.exp(-z[1][1]))),2),speed_jan2027=round(z[3],1),chi2_rise={str(m):round(float(q),1) for m,q in zip(MS,d)})
            print(f"{name:48s} best {MS[i]:4} chi2 {x[i]:.1f} 95% {RES[name]['range95']} 99.7% {RES[name]['range997']} rise 1.4:{d[3]:.1f} 2.3:{d[6]:.1f} 5:{d[10]:.1f} v2027 {z[3]:.1f}",flush=True);return r
        KP={}
        for tag,D in(('',DROP),(', odd pass kept',KEEP)):
            run('Gaia only'+tag,[],D=D);run('surveys of 1999'+tag,S,D=D);run('Harvard 24-inch'+tag,A,D=D);run('Harvard 8- and 10-inch'+tag,B,D=D);run('surveys, 8- and 10-inch'+tag,S+B,D=D);KP[tag]=run('all'+tag,A+B+S,D=D);run('all, errors doubled'+tag,x2(A+B+S),D=D);run('all, without Gaia speeds'+tag,A+B+S,D=D,speeds=1e3)
        run('all, 24-inch shares an unknown 100 mas error',A+B+S,shared=100.);run('all, star of 0.85 Suns',A+B+S,M1=.85);run('all, star of 1.05 Suns',A+B+S,M1=1.05);run('all, raw Gaia parallax',A+B+S,bias=0.)
        for d in(-1.2,1.3):   # UCAC4 place taken from its catalogue line (13.8, 9.9 mas a year) at another date
            u=S[1];run(f'all, UCAC4 exposure in {2017.5+u[0]+d:.1f}',A+B+S[:1]+[[u[0]+d,u[1]+13.8*d,u[2]+9.9*d]+u[3:]])
        print('speed in January 2027 (2027.05)');V=list(range(36,53))
        for tag,D in(('',DROP),(', odd pass kept',KEEP)):
            T=np.array([[z[0] for z in profile(pool,{m:[w[1] for w in KP[tag]]+LIB[m][::8] for m in MS},A+B+S,D=D,ext=([9.55],[v_],[.05]))] for v_ in V]);z=np.linspace(V[0],V[-1],3201)
            def iv(c):
                y=PchipInterpolator(V,c)(z);y-=y.min();return [round(float(z[y.argmin()]),1)]+[round(float(q),1) for q in z[y<3.8415][[0,-1]]]
            RES['speed January 2027'+tag]=dict(all_weights=iv(T.min(1)),at_weight={str(m):iv(T[:,MS.index(m)]) for m in(2.8,5,8,10,14,17)});print(tag or 'odd pass left out',RES['speed January 2027'+tag],flush=True)
    # check: the entry's own photographs, not used in the fit
    CH=[('Palomar 1956, entry',1956.2,190,-527),('Palomar 1956, checker',1956.2,200,-530),('UK 1979-80, entry',1979.8,180,-315),('UK 1979-80, checker',1979.91,149,-311),('UK 1992, entry',1992.18,43,-97),('Harvard 1901, entry',1901.53,681,-1051),('Harvard 1924, entry',1924.35,454,-826),('Harvard 1934, entry',1933.83,371,-804)];PT={};CV={}
    for m in(8,2.3,1.4):
        _,p,q,_=KP[''][MS.index(m)]
        def off(yr):
            t=np.atleast_1d(np.asarray(yr,float))-2017.5;ea,n,_=shape(p,t,.95,m);return q[0]+q[2]*t+(q[4]+BIAS)*ea+29.896-21.12317*(t+1.5),q[1]+q[3]*t+(q[4]+BIAS)*n-2.807-.03916*(t+1.5)
        PT[str(m)]={c[0]:[round(float(z[0])) for z in off(c[1])] for c in CH};yr=np.arange(1895,2020.6,.5);e,n=off(yr);CV[str(m)]=[[float(a),round(float(b),1),round(float(c),1)] for a,b,c in zip(yr,e,n)]
    RES['photographs of the entry, not used']=dict(measured={c[0]:c[2:] for c in CH},orbit=PT);json.dump(CV,open(f'{H}/curves.json','w'));json.dump(RES,open(f'{H}/results.json','w'),indent=1);print(json.dumps(RES['photographs of the entry, not used']));print(round(time.time()-t0),'s')
