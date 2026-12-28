"""Fakes along the same ridge, single eclipse times, wobble expected in Gaia positions, next eclipses"""
import ridge,joint,datetime
from ridge import *
from bary import corr
joint.L3=.045;D0=data(1.6);_a,_c,PB=one((1.6,.045,1,.18,True));_d=joint.data;_rv=joint.rv
def fake(i):
    g=np.random.default_rng(i);F=[(s,w,t,lc_model(PB,t,w,x)+np.hypot(e,2e-4)*1.12*g.normal(size=len(t)),e,x) for s,w,t,v,e,x in D0];ridge.data=lambda *a:F;ridge.rv=rvm(PB)+re*g.normal(size=len(rt));ES=np.array([.10,.14,.18,.22,.26]);R=[one((1.6,.045,1,e,True)) for e in ES];c=np.array([r[1] for r in R]);j=c.argmin();p=R[j][2];q=phys(p);return ES[j],p[7],q[0],q[1],q[2],q[3],c-c.min()
def tim(i):
    s,w,t,v,e,x=D0[i];g=np.hypot(e,2e-4)
    def f(z):p=PB.copy();m=lc_model(p,t-z[0]/1440,w,x)/g;A=np.c_[m,m*(t-t.mean())];y=v/g;return y-A@np.linalg.solve(A.T@A,A.T@y)
    r=least_squares(f,[0.],diff_step=1e-3,x_scale=1.);return s,w,r.x[0],(1/(r.jac.T@r.jac)[0,0])**.5*max(1,2*r.cost/len(t))**.5
if __name__=='__main__':
    with Pool(9) as q:T=q.map(tim,range(len(D0)));R=q.map(fake,range(18),1)
    print('single eclipses, minutes late:');[print('  S%d %s %+.2f +- %.2f'%(s,'main' if w==1 else 'second',a,b)) for s,w,a,b in T]
    A=np.array([r[:6] for r in R]);print('fakes made with e sin w .18: found',sorted(A[:,0]),'size ratio %.4f+-%.4f (true %.4f) R2 %.4f+-%.4f (true %.4f) M2 %.3f+-%.3f (true %.3f) M1 %.3f+-%.3f (true %.3f)'%(A[:,1].mean(),A[:,1].std(ddof=1),PB[7],A[:,3].mean(),A[:,3].std(ddof=1),phys(PB)[1],A[:,4].mean(),A[:,4].std(ddof=1),phys(PB)[2],A[:,5].mean(),A[:,5].std(ddof=1),phys(PB)[3]))
    m=[t for t in T if t[1]==1];n=np.array([0,1,3,4]);y=np.array([t[2] for t in m]);e=np.array([t[3] for t in m]);per=P+PB[0]*1e-3;c,V=np.polyfit(n,y,1,w=1/e,cov='unscaled');P2=per+c[0]/1440;T2=TM+PB[1]*1e-2+c[1]/1440;print('main eclipses: P %.5f+-%.5f T0 %.5f+-%.5f chi2 %.1f of 2'%(P2,V[0,0]**.5/1440,T2,V[1,1]**.5/1440,(((y-np.polyval(c,n))/e)**2).sum()))
    for k in(8,9,10,11,12,13):
        t=T2+k*P2;u=t-corr(np.array([t,t+1e-3]),RA,DE)[0]-69.2/86400;print('  next main',(datetime.datetime(2014,12,8,12)+datetime.timedelta(days=float(u))).strftime('%Y-%m-%d %H:%M UTC'),'+- %.1f min'%(1440*np.sqrt(V[1,1]+k*k*V[0,0]+2*k*V[0,1])/1440))
    e,w,*_=derive(PB);a1=PB[4]*1e3*P*86400*np.sqrt(1-e*e)/2/np.pi/1.496e11;print('orbit of the main star %.3f au = %.2f mas'%(a1,a1*3.872))
    BB=lambda J:18306/np.log((np.exp(18306/5470)-1)/J+1);print('surface ratio -> blackbody temperature',[(J,round(BB(J))) for J in(.098,.105,.114,.125,.141,.163,.191)])
