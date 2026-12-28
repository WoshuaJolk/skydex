"""How heavy is the unseen body? Gaia DR4 acceleration and jerk plus the Harvard pipeline positions. One Kepler orbit."""
import numpy as np,sys,json,time,multiprocessing as mp
from scipy.optimize import least_squares
D2=np.pi/180;M1=.95;PLX=2.5388+.0643;TR=2017.5
TG=np.linspace(2014.57,2020.05,45);U=TG-TR
DR4=dict(pos=(((116.70149122978-116.70148181379713)*np.cos(28.12136*D2)*3.6e6),(-28.12136460173557+28.12136382195962)*3.6e6),pm=(19.7472,-2.1111),acc=(-1.07132,-1.38313),jrk=(-.39050,.15902))
PM3=(21.12317,.03916)   # DR3 straight path, epoch 2016.0: plate offsets are measured from it
def pos(q,t,m1=M1):
    lm,lP,k,h,tp,ci,Om=q;m2=np.exp(lm);P=np.exp(lP);e=np.hypot(k,h);w=np.arctan2(h,k);a=((m1+m2)*P*P)**(1/3)*m2/(m1+m2)*PLX
    M=2*np.pi*((t-tp)/P);M=np.mod(M+np.pi,2*np.pi)-np.pi;E=M+.85*e*np.sign(np.sin(M))
    for _ in range(12):E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-1,1)
    x=a*(np.cos(E)-e);y=a*np.sqrt(1-e*e)*np.sin(E);X=x*np.cos(w)-y*np.sin(w);Y=x*np.sin(w)+y*np.cos(w);N=X*np.cos(Om)-Y*np.sin(Om)*ci;Ee=X*np.sin(Om)+Y*np.cos(Om)*ci
    n=2*np.pi/P;f=n*a/PLX*4.74047/(1-e*np.cos(E));vx=-f*np.sin(E);vy=f*np.sqrt(1-e*e)*np.cos(E);rv=(vx*np.sin(w)+vy*np.cos(w))*np.sqrt(max(0,1-ci*ci))
    return Ee,N,rv
def pred(q,t,m1=M1,rvs=False):
    """offset from the DR3 straight path at times t, after tying position and mean motion to DR4; acc, jerk"""
    E,N,_=pos(q,np.r_[TG,t],m1);o=[];aj=[]
    for v,c in((E,0),(N,1)):
        k=np.polyfit(U,v[:len(U)],3);aj.append((2*k[1],6*k[0]));l=np.polyfit(U,v[:len(U)],1)    # straight part as Gaia sees it
        o.append(v[len(U):]-(l[1]+l[0]*(t-TR))+DR4['pos'][c]+DR4['pm'][c]*(t-TR)-PM3[c]*(t-2016))
    return o,aj
G0=0
def quad(aj):return
def resid(q,obs,wg=1.,m1=M1):
    lm,lP,k,h,tp,ci,Om=q;e=np.hypot(k,h)
    if e>.97 or abs(ci)>1 or lP>8.5 or lP<1.2:return np.full(4+2*len(obs)+1,1e3)
    t=obs[:,0];(E,N),aj=pred(q,t,m1);g=[(aj[0][0]-DR4['acc'][0])/.01,(aj[1][0]-DR4['acc'][1])/.01,(aj[0][1]-DR4['jrk'][0])/.03,(aj[1][1]-DR4['jrk'][1])/.03]
    return np.r_[g,(E-obs[:,1])/obs[:,3],(N-obs[:,2])/obs[:,4],0.]
def fit1(a):
    lm,obs,seed,m1=a;g=np.random.default_rng(seed);b=(1e9,None)
    for _ in range(14):
        P=np.exp(g.uniform(np.log(6),np.log(900)));e=g.uniform(0,.9);w=g.uniform(0,6.28);x=np.array([np.log(P),e*np.cos(w),e*np.sin(w),2017+g.uniform(-.3,.3)*min(P,60),g.uniform(-1,1),g.uniform(0,6.28)])
        f=lambda z:resid(np.r_[lm,z],obs,m1=m1)
        try:r=least_squares(f,x,x_scale=[.1,.05,.05,.5,.1,.1],diff_step=1e-5,max_nfev=120)
        except Exception:continue
        if 2*r.cost<b[0]:b=(2*r.cost,np.r_[lm,r.x])
    return lm,b[0],b[1]
MS=np.array([.5,.8,1.1,1.4,1.8,2.3,2.8,3.4,4.1,5,6,7,8,9.5,11.5,14,17,21,26,32,45])
def prof(po,obs,m1=M1,ns=6):
    R=po.map(fit1,[(np.log(m),obs,s,m1) for m in MS for s in range(ns)],chunksize=1);o=[]
    for m in MS:o.append(min((r for r in R if r[0]==np.log(m)),key=lambda r:r[1]))
    return o
def rng(o,d):
    c=np.array([x[1] for x in o]);c=c-c.min();f=np.interp(np.linspace(np.log(MS[0]),np.log(MS[-1]),4000),np.log(MS),c);z=np.exp(np.linspace(np.log(MS[0]),np.log(MS[-1]),4000))[f<d];return z.min(),z.max()
A=np.array([[1902.3,535,-1074,183,122],[1924.4,344,-964,105,215],[1933.1,387,-771,107,101]],float);B=np.array([[1901.0,624,-1118,535,334],[1941.6,170,-809,211,333],[1924.1,-303,-1122,664,609],[1943.2,298,-796,239,292]],float)
if __name__=='__main__':
    t0=time.time();none=np.zeros((0,5));AL=np.r_[A,B];S=dict(gaia=(none,.95),a_series=(A,.95),other_series=(B,.95),all_plates=(AL,.95),all_doubled=(AL*[1,1,1,2,2],.95),star_080=(AL,.80),star_110=(AL,1.10));k=sys.argv[1];o,m1=S[k]
    with mp.Pool(5) as po:r=prof(po,o,m1,int(sys.argv[2]))
    c=np.array([x[1] for x in r]);print(k,'min chi2 %.1f (%d values) at %.1f'%(c.min(),4+2*len(o),MS[c.argmin()]),'95%%: %.1f-%.1f  99.7%%: %.1f-%.1f'%(*rng(r,3.84),*rng(r,8.8)),'chi2 at 1.4: +%.1f, 2.3: +%.1f, 4.6: +%.1f'%tuple(np.interp(np.log([1.4,2.3,4.6]),np.log(MS),c-c.min())),round(time.time()-t0),flush=True);print('   ',dict(zip(MS.tolist(),c.round(1).tolist())))
    json.dump([[float(np.exp(x[0])),x[1],x[2].tolist()] for x in r if x[2] is not None],open(f'orb_{k}.json','w'))
    if k=='all_plates':
        for x in r:
            q=x[2];v=pos(q,np.array([2017.3,2019.5,2027.05]))[2];print('m2 %.1f chi2 %.1f P %.0f e %.2f tp %.1f i %.0f  speed change 2017.3 to 2019.5 %+.1f, to 2027.05 %+.1f km/s (sign free)'%(np.exp(q[0]),x[1],np.exp(q[1]),np.hypot(q[2],q[3]),q[4],np.degrees(np.arccos(q[5])),v[1]-v[0],v[2]-v[0]))
