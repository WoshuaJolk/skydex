# speeds from Gaia spectra at the dip's phase; period and time; longest possible dip; how bright a hidden eclipsing star must be
from shape import *
GID={'a':'5726424232983666560','b':'2951971159017818880'}; ST={'a':(1.44,1.15),'b':(1.07,1.05)}
def rv(a):
    n,P,T0,D=S[a]; t,v,e=[],[],[]
    for r in csv.DictReader(open(f'{GID[a]}_EPOCH_PARAMETERS_RVS_SINGLE.csv')):
        if r['rv_validity_flag'].lower()!='true': continue
        t.append(float(r['obs_time_rv'])+2455197.5); v.append(float(r['radial_velocity'])); e.append(float(r['radial_velocity_error']))
    t,v,e=map(np.array,(t,v,e)); X=np.c_[np.ones(len(t)),-np.sin(2*np.pi*(t-T0)/P)]; J=np.exp(np.linspace(np.log(.3),np.log(30),40)); K=np.linspace(-40,60,1001); L=np.zeros(len(K))
    for j in J:
        w=1/(e*e+j*j); r=v[:,None]-X[:,1:2]*K; m=(w[:,None]*r).sum(0)/w.sum(); L=L+np.exp(-.5*(w[:,None]*(r-m)**2).sum(0)+.5*np.log(w).sum()-.5*np.log(w.sum())+100)
    L/=L.sum(); c=np.cumsum(L); pos=np.where(K>=0,L,0); cp=np.cumsum(pos/pos.sum()); return len(t),np.interp([.16,.5,.84],c,K),np.interp([.95,.9987],cp,K),np.median(e)
def mass(K,P,M): # companion mass in Jupiters, edge on, circular
    m=.01
    for _ in range(60): m=K*1e3/28.4329*(P/365.25)**(1/3)*(M+m/1047.6)**(2/3)
    return m
for a in (S if __name__=='__main__' else ()):
    n,P,T0,D=S[a]; k,q,u,e=rv(a); R,M=ST[a]; print(n,'speeds used %d, typical error %.1f km/s, K %.1f (%.1f to %.1f) km/s; limits 95%% %.1f, 3 sigma %.1f km/s = %.0f and %.0f Jupiter masses'%(k,e,q[1],q[0],q[2],*u,mass(u[0],P,M),mass(u[1],P,M)))
    O=light(a); t=np.concatenate([o[1] for o in O]); y=np.concatenate([o[2] for o in O]); w=1/np.concatenate([o[3] for o in O])**2; dt=np.concatenate([np.full(len(o[1]),o[4]) for o in O]); F,ra={'a':(3.0,.2),'b':(2.9,.2)}[a]; TM=np.median(t); T1=T0+round((TM-T0)/P)*P; best_=[]
    def g(P_,T_): x=abs((t-T_+P_/2)%P_-P_/2)*24; m=np.clip((F/2-x)/(ra*F),0,1); A,B,C=(w*m).sum(),(w*m*m).sum(),(w*m*y).sum(); W,Y=w.sum(),(w*y).sum(); return (C-A*Y/W)**2/(B-A*A/W)
    dP=np.arange(-12e-5,12.01e-5,.4e-5); dT=np.arange(-.03,.0301,.0015); Z=np.array([[g(P+p,T1+s) for s in dT] for p in dP]); sc=np.median([1.0]); z=Z-Z.max(); r2=2.0; Pm=np.exp(.5*z/r2); pp=Pm.sum(1)/Pm.sum(); tt=Pm.sum(0)/Pm.sum(); mp,mt=(pp*dP).sum(),(tt*dT).sum(); print('  period %.6f+-%.6f d, mid-dip %.4f+-%.4f BJD (entry %.5f)'%(P+mp,((pp*(dP-mp)**2).sum())**.5,T1+mt,((tt*(dT-mt)**2).sum())**.5,P))
    dep={'a':.0071,'b':.0209}[a]; Tm=13*(P/365.25)**(1/3)*(M/R**3)**(-1/3)*(1+dep**.5); print('  longest dip for this star on a round orbit %.2f h'%Tm)
    for r_,nm in((.2,'typical'),({'a':.3,'b':.3}[a],'97.5%')): kk=r_/(1-r_); print('  ramps %.2f (%s): radius ratio at most %.2f, true depth at most %.1f%%, so a hidden eclipsed star gives at least %.0f%% of the light'%(r_,nm,kk,100*kk*kk,100*dep/kk**2))
