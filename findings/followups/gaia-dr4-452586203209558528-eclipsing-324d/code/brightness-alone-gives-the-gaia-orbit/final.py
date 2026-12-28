"""Best fit, error chain, forecast test (fit without ASAS-SN), Gaia comparison, next dates."""
import orb;from orb import *;import emcee,time,json
from astropy.time import Time
def fit(q0,m):
    q=q0
    for k in range(5):r_=least_squares(res,q,x_scale=SC,args=(m,),diff_step=1e-3 if k%2 else 1e-4,max_nfev=40);q=r_.x
    return 2*r_.cost,q
allm=np.ones(len(t),bool);A_=np.isin(B,(1,2))
def lp(q):
    v=res(q,allm);return -.5*(v@v) if abs(v).max()<900 else -np.inf
def der(q):
    P,tm,c,d,S,k,ci=q[:7];e=np.hypot(c,d);w=np.arctan2(d,c);x=(conj(P,0,e,w,True)+conj(P,0,e,w,False))/2;ta=tm-x+conj(P,0,e,w,True);tb=tm-x+conj(P,0,e,w,False)
    ta-=round((ta-58891.3)/P)*P;tb-=round((tb-58788.7)/P)*P
    return dict(P=P,tA=ta,tB=tb,e=e,w_gaia_star=(np.degrees(w)+180)%360,r_small=S/(1+k),r_big=S*k/(1+k),k=k,incl=np.degrees(np.arccos(ci)),light_big_g=1/(1+np.exp(-q[7])),light_big_r=1/(1+np.exp(-q[9])),surf_g=np.exp(q[7])/k**2,surf_r=np.exp(q[9])/k**2)
if __name__=='__main__':
    q0=np.loadtxt('orb.txt');c,q=fit(q0,allm);print('all: chi2 %.1f n %d; near eclipses %.1f of %d'%(c,len(t),(res(q,near)[:near.sum()]**2).sum(),near.sum()))
    m=~A_;c1,q1=fit(q0,m);n=near&A_;z=model(q1,t[n],B[n])-q1[10:15][B[n]];r2=r[n];zp=np.array([np.average(r[A_&~near&(B==b)]) if (A_&(B==b)).any() else 0 for b in range(5)]);r2=r2-zp[B[n]];s2=s[n];print('fit without ASAS-SN: P %.4f'%q1[0],'ASAS-SN nights near eclipses',n.sum(),'no eclipse chi2 %.0f'%((r2/s2)**2).sum(),'forecast %.0f'%(((r2-z)/s2)**2).sum(),'depth scale %.3f +- %.3f'%((r2*z/s2**2).sum()/(z*z/s2**2).sum(),(z*z/s2**2).sum()**-.5))
    for y0,y1 in((57200,57350),(58400,58520),(58780,58800),(59100,59900),(60100,60550),(60700,60760),(61030,61080),(61350,61400)):
        j=(t[n]>y0)&(t[n]<y1)&(z>.05)
        if j.any():w=1/s2[j]**2;print(Time((y0+y1)/2,format='mjd').iso[:7],'nights',j.sum(),'measured %.3f +- %.3f forecast %.3f chi2 %.1f'%((w*r2[j]).sum()/w.sum(),w.sum()**-.5,(w*z[j]).sum()/w.sum(),(((r2-z)/s2)[j]**2).sum()))
    dts=np.arange(-160,161,1.);f=lambda dt:(((r2-(model(q1,t[n]+dt,B[n])-q1[10:15][B[n]]))/s2)**2).sum()
    na=A_;R_=r-zp[B];g0=((R_[na]/s[na])**2).sum();G=[g0-(((R_[na]-(model(q1,t[na]+dt,B[na])-q1[10:15][B[na]]))/s[na])**2).sum() for dt in dts];G=np.array(G);print('gain at the right time %.0f; shifted by more than 12 d: best %.0f'%(G[160],G[abs(dts)>12].max()),'at',dts[abs(dts)>12][G[abs(dts)>12].argmax()])
    c0=((q[:15]));g=np.random.default_rng(1);X=q+g.normal(size=(60,15))*np.r_[.005,.02,.0003,.005,.001,.01,.002,.01,.02,.01,[.0005]*5];X[:,6]=abs(X[:,6]);t0=time.time()
    with mp.Pool(10) as po:
        E=emcee.EnsembleSampler(60,15,lp,pool=po,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.StretchMove(),.3)]);k=0
        while time.time()-t0<50:E.run_mcmc(None if k else X,100);k+=100
    C=E.get_chain()[k//3:];print('steps',k,'acc',E.acceptance_fraction.mean().round(2),'tau',emcee.autocorr.integrated_time(C,tol=0,quiet=True).max().round());F=C.reshape(-1,15);F=F[g.choice(len(F),2000)];T_=pd.DataFrame([der(x) for x in F])
    for c in T_:print('%-12s %.4f +- %.4f'%(c,T_[c].mean(),T_[c].std()),' 95%% %.4f %.4f'%tuple(T_[c].quantile([.025,.975])))
    for lab,N in(('tA',range(7,11)),('tB',range(8,12))):
        for k in N:v=T_[lab]+k*T_.P;print(lab,k,Time(v.mean(),format='mjd').iso[:16],'+- %.2f d'%v.std())
    # Gaia velocity orbit
    n_=20000;a=g.normal(size=(n_,4));dw=a[:,0];dT=.9733*dw+np.sqrt(1-.9733**2)*a[:,1];P=323.7627+1.688*a[:,2];e=np.clip(.2891+.0582*a[:,3],.01,.8);w=np.radians(198.88+12.64*dw);tp=R0-51.937+12.605*dT
    for lab,tt,fr in(('big star hidden = B',T_.tB.mean(),True),('small star hidden = A',T_.tA.mean(),False)):
        v=conj(P,tp,e,w,fr);v=v+np.round((tt-58788.7*0-v)/323.8)*P-tt;print('Gaia forecast',lab,'off by %.1f +- %.1f d'%(np.median(v),v.std()))
    for M in(1.6,2.,2.4):a_=4.2083*(M*T_.P.mean()**2)**(1/3);K=2*np.pi*a_*695700/2/(T_.P.mean()*86400)/np.sqrt(1-.292**2);print('total mass',M,'a',round(a_,1),'radii',round(a_*T_.r_big.mean(),1),round(a_*T_.r_small.mean(),1),'K for equal masses %.1f km/s (Gaia 17.4 +- 0.9)'%K)
    x=np.linspace(-120,210,1200);tt=T_.tA.mean()+x;b0=np.full(1200,0);mm=model(q,tt,b0)-q[10];ph=lambda t:((t-T_.tA.mean()+120)%T_.P.mean())-120
    keep=np.minimum(abs(x),abs(x+102.64))<9;json.dump(dict(line=[[round(float(a),2),round(float(b_),4)] for a,b_ in zip(x[keep],mm[keep])],z=[[round(float(ph(a)),2),round(float(b_),3)] for a,b_ in zip(t[(B==0)&near],r[(B==0)&near])],a=[[round(float(ph(a)),2),round(float(b_),3)] for a,b_ in zip(t[A_&near],r[A_&near])]),open('plot.json','w'))
    # length of the eclipses and of the total part
    Z=[]
    for x in F[:400]:
        P,tm,c,d,S,k,ci=x[:7];e=np.hypot(c,d);w=np.arctan2(d,c);o=der(x);u=np.arange(-9,9,.01);v=[]
        for key in('tA','tB'):
            tt=o[key]+u;Tp=tm-(conj(P,0,e,w,True)+conj(P,0,e,w,False))/2;nu,rr=kep((2*np.pi*(tt-Tp)/P+np.pi)%(2*np.pi)-np.pi,e);dd=rr*np.sqrt(1-np.sin(nu+w)**2*(1-ci*ci));v+=[(dd<S).sum()*.01,(dd<o['r_big']-o['r_small']).sum()*.01]
        y=model(x,np.array([o['tA'],o['tB'],o['tA'],o['tB']]),np.array([0,0,3,3]))-x[[10,10,13,13]];Z.append(v+list(y))
    Z=np.array(Z)
    for i,l in enumerate('A length|A total part|B length|B ring part|A depth g|B depth g|A depth r|B depth r'.split('|')):print('%-14s %.3f +- %.3f'%(l,Z[:,i].mean(),Z[:,i].std()))
