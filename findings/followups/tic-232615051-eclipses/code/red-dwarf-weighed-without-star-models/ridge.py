"""Chi2 along the weak direction: e sin w forced, all else refitted"""
import joint
from joint import *
from multiprocessing import Pool
joint.RG=np.sqrt((np.arange(120)+.5)/120);joint.MUg=np.sqrt(1-joint.RG**2)
def one(a):
    rad,l3,deg,es,us=a;joint.L3=l3;D=data(rad,EV,deg);n=len(D);b=None
    for ci in(.0028,.0040):
        def f(z):
            p=S0+np.r_[z[:3],0,z[3:10]]*SC;p[3]=es;r=[]
            for i,(s,w,t,v,e,x) in enumerate(D):g=np.hypot(e,2e-4);m=lc_model(p,t,w,x)/g;A=np.c_[m,m*(t-t.mean())];y=v/g;r.append(y-A@np.linalg.solve(A.T@A,A.T@y))
            if us:r.append((rv-rvm(p))/re)
            else:r.append([(p[4]-9.3)/.5,(p[5]+19.7)/.4])
            return np.concatenate(r+[[(p[10]-.33)/.1]])
        z=np.zeros(10);z[7]=(ci-S0[8])/SC[8];z[5]=(.0052*1.355-S0[6])/SC[6];z[6]=(.355-.33)/SC[7]
        r=least_squares(f,z,diff_step=1e-5,max_nfev=25)
        if b is None or r.cost<b.cost:b=r
    p=S0+np.r_[b.x[:3],0,b.x[3:10]]*SC;p[3]=es;return a,2*b.cost,p
if __name__=='__main__':
    ES=np.arange(.10,.33,.02);G=[(1.6,.045,1),(2.6,.14,1),(1.6,.045,2)];J=[(*g,e,True) for g in G for e in ES]
    with Pool(9) as q:R=list(q.imap(one,J,1))
    B=None
    for g in G:
        X=[r for r in R if r[0][:3]==g];m=min(r[1] for r in X);sc=m/662;print('aperture %.1f other light %.3f baseline %d: lowest chi2 %.1f'%(*g,m))
        for a,c,p in X:e,w,i,r1,r2,lg,rho=derive(p);q=phys(p);print('  e sin w %.2f e %.3f w %.1f d %.1f (scaled %.1f) K1 %.2f k %.4f tilt %.3f surface %.3f logg2 %.3f | R %.3f %.3f M %.3f %.3f'%(a[3],e,w,c-m,(c-m)/sc,p[4],p[7],i,p[9],lg,q[0],q[1],q[3],q[2]))
