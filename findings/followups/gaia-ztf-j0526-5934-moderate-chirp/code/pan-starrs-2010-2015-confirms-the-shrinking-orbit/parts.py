"""Pieces: rate without ZTF, rate with a free drift of ZTF, time shift of each data set against the final clock, the test on Pan-STARRS alone with planted waves, and the 2027 forecast"""
from joint import *
def main(img):
    S,PS=load(img);ST=[(a,b,c,0.) for a in(-250,-150,-50,50,150,250) for b in(1.,2.,3.) for c in(-4.,-8.)];z,_=go(S,{},'rate',ST);S=scale(S,z.x);z,_=go(S,{},'rate',[tuple(z.x)+(0,)]);q0=z.x
    a=lin(*S['zr'],cyc(S['zr'][0],q0))[1];AA=[a]
    def M(p,a=None):a=AA[0] if a is None else a;return 1+a[1]/a[0]*np.cos(4*np.pi*p)+a[2]/a[0]*np.sin(2*np.pi*p)+a[3]/a[0]*np.cos(2*np.pi*p)
    def pchi(q,off=0.,Y=None):
        c=0;a=lin(*S['zr'],cyc(S['zr'][0],q))[1]      # shape of the wave as ZTF r shows it for this clock
        for n,(t,y,e) in PS.items():
            y=y if Y is None else Y[n];m=M(cyc(t-off/86400,q),a);w=1/e**2;k=(w*m*y).sum()/(w*m*m).sum();c+=(((y-k*m)/e)**2).sum()
        return c
    G=np.arange(-307,308,2.)
    def best(q,Y=None):g=np.array([pchi(q,o,Y) for o in G]);i=g.argmin();k=G[(g<g[i]+1)&(abs(G-G[i])<80)];return G[i],np.ptp(k)/2,g[i]
    flat=sum(((y-(y/e**2).sum()/(1/e**2).sum())**2/e**2).sum() for t,y,e in PS.values());nP=sum(len(v[0]) for v in PS.values());print('## Pan-STARRS',img,nP,'points, mean day %.0f; no wave: chi2 %.1f'%(np.mean(np.concatenate([v[0] for v in PS.values()])),flat))
    for d in(None,0.,-4.,-7.,-8.25):
        q=q0 if d is None else np.r_[min((least_squares(lambda x:resid(lambda t:cyc(t,[x[0],x[1],d]),S,{}),s[:2],x_scale=[5,.005]) for s in [tuple(q0)]+ST[:12:2]),key=lambda z:z.cost).x,d];b=best(q);b=((b[0]+154)%307.6-154,b[1],b[2]);print('  clock of Gaia+ZTF, rate %s: chi2 at the forecast %.1f; Pan-STARRS late by %.0f +- %.0f s (chi2 %.1f)'%('%.2f'%q[2],pchi(q),*b))
    g=np.array([pchi(q0,o) for o in G]);print('  random shifts that fit as well as the forecast (rate %.2f): %.0f%%'%(q0[2],100*np.mean(g[abs(G)<=154]<=pchi(q0))))
    r=np.random.default_rng(4);o=[]
    for _ in range(150):Y={n:M(cyc(t,q0))+r.normal(0,1,len(t))*e for n,(t,y,e) in PS.items()};o.append(best(q0,Y)[0])
    o=(np.array(o)+154)%307.6-154;print('  planted waves come back at %.0f +- %.0f s'%(o.mean(),o.std()))
    zz,_=go({k:v for k,v in S.items() if k!='G'},PS,'rate',[tuple(q0)+(0,)]+ST[::4]);v=np.linalg.inv(zz.jac.T@zz.jac);print('without Gaia: rate %.2f +- %.2f'%(zz.x[2],v[2,2]**.5))
    # without ZTF: shape from ZTF kept as fixed template
    f=lambda x:np.concatenate([lin(*S['G'],cyc(S['G'][0],x))[0]]+[ (lambda t,y,e:(lambda m:(y-(m*y/e**2).sum()/(m*m/e**2).sum()*m)/e)(M(cyc(t,x))))(*PS[n]) for n in PS]);z=min((least_squares(f,s[:3],x_scale=[5,.005,1]) for s in [tuple(q0)]+ST),key=lambda z:z.cost);v=np.linalg.inv(z.jac.T@z.jac);print('without ZTF (Gaia + Pan-STARRS): rate %.2f +- %.2f, chi2 %.1f'%(z.x[2],v[2,2]**.5,2*z.cost));print('   rate held:',' '.join('%g: +%.1f'%(d,2*min(least_squares(lambda x:f([x[0],x[1],d]),s[:2],x_scale=[5,.005]).cost for s in [tuple(q0)]+ST[::2])-2*z.cost) for d in(0,-2,-4,-6.4,-8.25)))
    def drift(x):
        d=lambda t:cyc(t-x[3]*(t-1249)/365.25/86400,x);r=[lin(*S['G'],cyc(S['G'][0],x))[0]]+[lin(*S[n],d(S[n][0]))[0] for n in S if n!='G'];
        for n,(t,y,e) in PS.items():m=M(cyc(t,x));r.append((y-(m*y/e**2).sum()/(m*m/e**2).sum()*m)/e)
        return np.concatenate(r)
    z=least_squares(drift,np.r_[q0,0.],x_scale=[5,.005,1,3]);v=np.linalg.inv(z.jac.T@z.jac);print('ZTF allowed to drift: rate %.2f +- %.2f, drift %.1f +- %.1f s/yr'%(z.x[2],v[2,2]**.5,z.x[3],v[3,3]**.5))
    z,_=go(S,PS,'rate',[tuple(q0)+(0,)]);q=z.x;V=np.linalg.inv(z.jac.T@z.jac);zc,_=go(S,PS,'const',ST)
    s2=1 if lin(*S['zr'],cyc(S['zr'][0],q))[1][1]<0 else 0
    for t0,nm in((4436.503066,'entry 31 Jan 2027'),(4495.501174,'entry 31 Mar 2027')):
        def mn(x):    # minimum of the double wave closest to t0
            c=cyc(np.array([t0]),x)[0];amin=0. if s2 else .25;k=np.round((c-amin)*2)/2+amin;return t0+(k-c)*(P0-6.4e-12*2000)+0
        J=np.array([(mn(q+np.eye(3)[i]*h)-mn(q))/h for i,h in enumerate((.5,.0005,.05))]);print('  minimum near %s: BJD(TDB) %.6f +- %.1f s; %+.1f s against the entry; constant clock %+.1f s'%(nm,2457000+mn(q),86400*(J@V@J)**.5,86400*(mn(q)-t0),((86400*(mn(np.r_[zc.x[:2],0.])-mn(q))+154)%307.6)-154))
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'mean')
