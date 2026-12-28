"""Fit from many starting points to the TESS eclipses and quiet years, the Gaia velocities and the Gaia DR4 wide orbit. ASAS-SN is NOT used here."""
import sys,time,pickle,glob,warnings;warnings.filterwarnings("ignore")
from model import *
from scipy.optimize import least_squares
#        time      front  depth  err  width err  time-err(min)
EC=np.array([[3175.31444,1,10.9,.6,4.23,.25,2],[3197.51116,1,11.5,.3,4.35,.25,2],[3885.46986,1,5.0,.4,3.11,.25,3],[3929.84207,1,5.1,.3,3.13,.25,3],[3160.8286,0,.96,.1,7.1,.7,8],[3205.2159,0,1.17,.1,8.0,.7,8]])
# quiet windows: start, end, front (1 main, 0 second), largest light loss allowed (1 sigma, %)
OFF=[(1325,1353,1,.3),(1325,1353,0,.3),(2088.5,2114,1,.3),(2088.5,2114,0,.3),(3881,3932,0,.2),(4155,4205,1,.2),(4155,4201,0,.25),(4236,4252,1,.3)]
RVE=1.5*np.hypot(rv.radial_velocity_error.values,3.);RVV=rv.radial_velocity.values
wrap=lambda a,p:(a+p/2)%p-p/2
DM=5*np.log10(1000/1.50)-5
sun=dict(G=13.350-DM-.03,RP=12.888-DM-.02,BP=13.642-DM-.04,J=12.347-DM-.01,K=11.959-DM)
WIDE=[(554.587,2.),(.4952,.032),(124.92,1.93),(166.96,5.2),(754.9,6.8),(.430,.015)]
def parts(p,h=.25):
    d=dict(zip(N,p));ec,V,sn=sim(p,t0=-100.,t1=4260.,h=h);F,R,f=lights(p);r={};tr,dr,wr=[],[],[]
    for t,fr,dd,de,ww,we,te in EC:
        q=ec[ec[:,3]==fr]
        if len(q)==0:return None
        q=q[[np.argmin(abs(q[:,0]-t))]];D_,W_=depths(q,R,f);b=q[0,1]/RS
        if D_[0]==0:D_[0]=-10*(b-R.sum())
        tr.append((q[0,0]-t)*1440/te);dr.append((D_[0]-dd)/de);wr.append((W_[0]-ww)/we)
    r['time']=np.array(tr);r['depth']=np.array(dr);r['width']=np.array(wr);o=[]
    for a,b,fr,s in OFF:
        q=ec[(ec[:,0]>a)&(ec[:,0]<b)&(ec[:,3]==fr)];D_,_=depths(q,R,f);o.append(np.sqrt(np.sum((D_/s)**2)))
    r['none']=np.array(o);r['rv']=(V[:,0]+d['gam']-RVV)/RVE
    X=sn[:9].reshape(3,3);U=sn[9:].reshape(3,3);m=p[:3];m12=m[0]+m[1];M=sum(m);c=(m[0]*X[0]+m[1]*X[1])/m12;u=(m[0]*U[0]+m[1]*U[1])/m12
    o2=elem(X[2]-c,U[2]-u,M);fG=F['G']/F['G'].sum();aph=o2['a']*(m[2]/M-fG[2]);tp=TG-o2['M']/2/np.pi*o2['P'];w=WIDE
    r['wide']=np.array([(o2['P']-w[0][0])/w[0][1],(o2['e']-w[1][0])/w[1][1],(np.degrees(o2['i'])-w[2][0])/w[2][1],wrap(np.degrees(o2['om'])-w[3][0],180)/w[3][1],wrap(tp-w[4][0],554.587)/w[4][1],(aph-w[5][0])/w[5][1]])
    r['mag']=np.array([(-2.5*np.log10(F[b].sum())-sun[b])/.1 for b in sun]);r['prior']=np.array([(d['rA']-1)/.12,(d['rB']-1)/.07,d['dB']/.3,d['dC']/.3]);return r
lo=np.array([.8,.12,.1,22.0,-.8,-.8,-20,1.2,535,-.9,-.9,-20,1.9,-7,-20,.75,.8,-1.5,-1.5]);hi=np.array([1.45,.8,1.2,22.4,.8,.8,20,1.94,575,.9,.9,20,2.45,7,20,1.7,1.25,1.5,1.5])
SC=np.array([.05,.03,.05,.01,.02,.02,.05,.01,1,.03,.03,.05,.03,.05,1,.03,.03,.1,.1]);NR=6*3+len(OFF)+len(rv)+6+5+4
def res(p,soft=1.):
    r=parts(p)
    if r is None or not np.isfinite(np.concatenate(list(r.values()))).all():return np.full(NR,1e4)
    r['time']=r['time']/soft;return np.concatenate(list(r.values()))
def chi(p):
    r=parts(p);return {a:round(float((b**2).sum()),1) for a,b in r.items()},sum((b**2).sum() for b in r.values())
def start(g):
    p=np.zeros(19);p[0]=g.uniform(1.,1.2);p[1]=g.uniform(.3,.5);p[2]=g.uniform(.4,.8);p[3]=22.19+g.normal()*.02
    ec=.24+g.normal()*.02;es=g.choice([-1,1])*g.uniform(.15,.4);p[4],p[5]=ec,es
    e=np.hypot(ec,es);w=np.arctan2(es,ec);nu=-np.pi/2-w;EE=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2));M=EE-e*np.sin(EE);p[6]=(M+2*np.pi*(T0-3197.5112)/p[3]+np.pi)%(2*np.pi)-np.pi
    p[7]=np.pi/2+g.normal()*.01;p[8]=554.6;w2=np.radians(166.96+180*g.integers(2)+g.normal()*5);e2=np.clip(g.normal(.49,.03),.3,.65);p[9],p[10]=e2*np.cos(w2),e2*np.sin(w2)
    p[11]=(2*np.pi*(T0-754.9)/554.6+g.normal()*.1+np.pi)%(2*np.pi)-np.pi;p[12]=np.radians(124.9+g.normal()*2);p[13]=g.uniform(-np.pi,np.pi);p[14]=0;p[15]=p[16]=1
    return np.clip(p,lo+1e-6,hi-1e-6)
T_END=None
def polish(p,plan=((100,12),(30,12),(8,15),(2.5,20),(1,30)),cut=4000):
    for soft,n in plan:
        if T_END and time.time()>T_END:return 1e9,p
        q=least_squares(res,p,args=(soft,),bounds=(lo,hi),x_scale='jac' if soft==1 else SC,loss='soft_l1' if soft>1 else 'linear',max_nfev=n,diff_step=1e-6);p=q.x
        if soft==8 and np.sum(res(p,8)**2)>cut:return 1e9,p
    return chi(p)[1],p
def go(a):
    seed,base=a;g=np.random.default_rng(seed)
    if base is None:
        c=[start(g) for _ in range(60)];s=[np.sum(np.arctan(res(p,60)**2/50)*50) for p in c];return polish(c[int(np.argmin(s))])+(seed,)
    p=np.clip(base+SC*g.normal(size=19)*g.choice([0,.3,1,3]),lo+1e-6,hi-1e-6);return polish(p,((8,15),(2,25),(1,60)))+(seed,)
def pool_(cut=1500):
    P_=[]
    for f in glob.glob('fit_*.pkl'):P_+=pickle.load(open(f,'rb'))
    return sorted([a for a in P_ if a[0]<cut],key=lambda a:a[0])
def show(R_,n=6):
    for c,p,s in R_[:n]:print(round(c,1),s,chi(p)[0]);print('   ',{a:round(float(b),3) for a,b in zip(N,p)})
    print([round(c) for c,_,_ in R_ if c<1e5])
if __name__=='__main__':
    import multiprocessing as mp
    s0,n,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];T_END=time.time()+55;P0=pool_()[:16] if mode=='kick' else [None]
    jobs=[(s,None if mode=='new' else P0[k%len(P0)][1]) for k,s in enumerate(range(s0,s0+n))];R_=[]
    with mp.Pool(10) as P_:
        for r in P_.imap_unordered(go,jobs):R_.append(r)
    R_.sort(key=lambda a:a[0]);pickle.dump(R_,open(f'fit_{s0}.pkl','wb'));show(R_)
