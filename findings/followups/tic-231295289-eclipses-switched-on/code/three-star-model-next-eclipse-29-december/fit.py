"""Fit from many starting points. ASAS-SN is NOT used here."""
import warnings;warnings.filterwarnings("ignore")
import sys,time,pickle
from model import *
from scipy.optimize import least_squares
E=pd.read_csv('tj/eclipses.csv');ET=E.mid_btjd.values;EF=(E.eclipse=='primary').astype(int).values;EDp=E.depth_pct.values;EW=E.full_width_h.values
RVE=1.8*rv.radial_velocity_error.values;RVV=rv.radial_velocity.values
OFF=[(1385,1406,.4),(1410,1436,.6),(2115,2143,.25)]
wrap=lambda a,p:(a+p/2)%p-p/2
sun=dict(G=13.997-7.98-.05,RP=13.302-7.98-.03,BP=14.537-7.98-.06,J=12.434-7.98-.01,K=11.842-7.98)
def parts(p,h=.2):
    d=dict(zip(N,p));ec,V,sn=sim(p,h=h);F,R,f=lights(p);r={}
    tr,dr,wr=[],[],[]
    dep,wid=None,None
    for t,fr,dd,ww in zip(ET,EF,EDp,EW):
        q=ec[ec[:,3]==fr]
        if len(q)==0:return None
        q=q[[np.argmin(abs(q[:,0]-t))]];D_,W_=depths(q,R,f);b=q[0,1]/RS
        if D_[0]==0:D_[0]=-20*(b-R.sum())
        tr.append((q[0,0]-t)*1440/1.5);dr.append((D_[0]-dd)/(.3+.015*dd));wr.append((W_[0]-ww)/.3)
    r['time']=np.array(tr);r['depth']=np.array(dr);r['width']=np.array(wr)
    o=[]
    for a,b,s in OFF:
        q=ec[(ec[:,0]>a)&(ec[:,0]<b)];D_,_=depths(q,R,f);o.append(np.sqrt(np.sum((D_/s)**2)))
    r['none']=np.array(o)
    r['rv']=(V[:,0]+d['gam']-RVV)/RVE
    X=sn[:9].reshape(3,3);U=sn[9:].reshape(3,3);m=p[:3];m12=m[0]+m[1];M=sum(m);c=(m[0]*X[0]+m[1]*X[1])/m12;u=(m[0]*U[0]+m[1]*U[1])/m12
    o2=elem(X[2]-c,U[2]-u,M);fG=F['G']/F['G'].sum();aph=o2['a']*(m[2]/M-fG[2])
    tp=TG-o2['M']/2/np.pi*o2['P']
    r['wide']=np.array([(o2['P']-220.755)/1.5,(o2['e']-.439)/.129,(np.degrees(o2['i'])-82.7)/3.3,wrap(np.degrees(o2['om'])-343.4,180)/15,wrap(tp-(388.99-29.63),220.755)/10,(aph-.1457)/.011])
    r['mag']=np.array([(-2.5*np.log10(F[b].sum())-sun[b])/.1 for b in sun])
    r['prior']=np.array([(d['rA']-1)/.07,(d['rB']-1)/.07,d['dB']/.3,d['dC']/.3])
    return r
lo=np.array([.5,.15,.1,16.9,-.7,-.7,-20,1.2,212,-.8,-.8,-20,1.1,-1.6,-20,.8,.8,-1.5,-1.5]);hi=np.array([1.1,1.0,1.1,17.25,.7,.7,20,1.94,230,.8,.8,20,1.75,1.6,60,1.25,1.25,1.5,1.5])
NR=8*3+3+len(rv)+6+5+4;SC=np.array([.05,.05,.05,.01,.02,.02,.05,.01,1,.05,.05,.1,.03,.05,2,.03,.03,.1,.1])
def res(p,soft=1.):
    r=parts(p)
    if r is None or not np.isfinite(np.concatenate(list(r.values()))).all():return np.full(NR,1e4)
    r['time']=r['time']/soft;return np.concatenate(list(r.values()))
def chi(p,**k):
    r=parts(p,**k);return {a:round(float((b**2).sum()),1) for a,b in r.items()},sum((b**2).sum() for b in r.values())
def start(g):
    p=np.zeros(19);p[0]=g.uniform(.7,.85);p[1]=g.uniform(.35,.7);p[2]=g.uniform(.3,.8);p[3]=17.07+g.normal()*.02
    # relative orbit B about A: B in front (primary) when z_B<z_A, om+nu=-90 deg
    ec=g.uniform(.15,.3)*g.choice([-1,1]);es=g.uniform(-.35,.35);p[4],p[5]=ec,es
    e=np.hypot(ec,es);w=np.arctan2(es,ec);nu=-np.pi/2-w;EE=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2));M=EE-e*np.sin(EE);p[6]=(M+2*np.pi*(T0-3960.1934)/p[3]+np.pi)%(2*np.pi)-np.pi
    p[7]=np.pi/2+g.normal()*.02;p[8]=220.75;w2=np.radians(343.4+180*g.integers(2)+g.normal()*15);e2=np.clip(g.normal(.4,.1),.1,.65);p[9],p[10]=e2*np.cos(w2),e2*np.sin(w2)
    p[11]=(2*np.pi*(T0-359.4)/220.75+g.normal()*.5+np.pi)%(2*np.pi)-np.pi;p[12]=np.radians(82.7+g.normal()*3);p[13]=g.uniform(-1,1);p[14]=22;p[15]=p[16]=1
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
    k=SC*g.normal(size=19)*g.choice([0,.3,1,3]);
    if g.random()<.3:k[13]=-2*base[13]          # flip the node difference
    if g.random()<.3:k[7]=np.pi-2*base[7]       # other side of edge-on
    p=np.clip(base+k,lo+1e-6,hi-1e-6);return polish(p,((8,15),(2,25),(1,60)))+(seed,)
def show(R_,n=5):
    for c,p,s in R_[:n]:print(round(c,1),s,chi(p)[0]);print('   ',{a:round(float(b),3) for a,b in zip(N,p)})
    print([round(c) for c,_,_ in R_ if c<1e5])
if __name__=='__main__':
    import multiprocessing as mp,glob
    s0,n,mode=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];T_END=time.time()+45
    pool=[]
    for f in glob.glob('fit_*.pkl'):pool+=pickle.load(open(f,'rb'))
    pool=sorted([a for a in pool if a[0]<1500],key=lambda a:a[0])[:6]
    jobs=[(s,None if mode=='new' else pool[int(min(len(pool)-1,k%6//(1 if mode=='kick' else 9)))][1]) for k,s in enumerate(range(s0,s0+n))]
    R_=[]
    with mp.Pool(10) as P_:
        for r in P_.imap_unordered(go,jobs):R_.append(r)
    R_.sort(key=lambda a:a[0]);pickle.dump(R_,open(f'fit_{s0}.pkl','wb'));show(R_)
