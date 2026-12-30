"""The strictest test: ZTF gets its own time offset AND its own drift. And: do Gaia and ZTF agree in the years when both looked (2018-2020)?"""
from joint import *
def main(img):
    S,PS=load(img);ST=[(a,b,c,0.) for a in(-250,-150,-50,50,150,250) for b in(1.,2.,3.) for c in(-4.,-8.)];z,_=go(S,{},'rate',ST);S=scale(S,z.x);z,_=go(S,PS,'rate',[tuple(z.x)+(0,)]);q0=z.x
    a=lin(*S['zr'],cyc(S['zr'][0],q0))[1];M=lambda p:1+a[1]/a[0]*np.cos(4*np.pi*p)+a[2]/a[0]*np.sin(2*np.pi*p)+a[3]/a[0]*np.cos(2*np.pi*p)
    def f(x,pin=(0,0),D=None):
        q=[x[0],x[1],x[2] if D is None else D];o=x[3]*(1-pin[0]);k=x[4]*(1-pin[1]);r=[lin(*S['G'],cyc(S['G'][0],q))[0]]+[lin(*S[n],cyc(S[n][0]-(o+k*(S[n][0]-TR)/365.25)/86400,q))[0] for n in S if n!='G']
        for n,(t,y,e) in PS.items():m=M(cyc(t,q));r.append((y-(m*y/e**2).sum()/(m*m/e**2).sum()*m)/e)
        return np.concatenate(r+[[x[3]*pin[0],x[4]*pin[1]]])
    for nm,pin in(('same clock for all',(1,1)),('ZTF with own offset',(0,1)),('ZTF with own drift (zero at day 3000)',(1,0)),('ZTF with own offset and drift',(0,0))):
        z=least_squares(f,np.r_[q0,0,0],x_scale=[5,.005,1,5,3],args=(pin,));v=np.linalg.pinv(z.jac.T@z.jac);z0=min((least_squares(f,np.r_[q0[0]+a_,q0[1]+b_,-3,c_,d_],x_scale=[5,.005,1,5,3],args=(pin,0.)) for a_ in(-60,0,60) for b_ in(-.01,0,.01) for c_ in(0,40) for d_ in(0,-20)),key=lambda z:z.cost);print('%-40s rate %.2f +- %.2f, offset %.1f, drift %.1f s/yr, chi2 %.1f; constant clock +%.1f (needs offset %.0f s, drift %.0f s/yr)'%(nm,z.x[2],v[2,2]**.5,z.x[3],z.x[4],2*z.cost,2*z0.cost-2*z.cost,z0.x[3]*(1-pin[0]),z0.x[4]*(1-pin[1])))
    # the same years: 2018.25-2020.05
    def late(n,lo,hi):
        t,y,e=S[n];k=(t>lo)&(t<hi);G=np.arange(-150,151,2.);c=np.array([(lin(t[k],y[k],e[k],cyc(t[k]-d/86400,q0),True)[0]**2).sum()+ (1e3 if lin(t[k],y[k],e[k],cyc(t[k]-d/86400,q0),True)[1][1]*a[1]<0 else 0) for d in G]);i=c.argmin();h=G[c<c[i]+1];return k.sum(),G[i],np.ptp(h)/2
    for lo,hi in((-100,600),(600,1205),(1205,1860),(1860,2600),(2600,3300),(3300,4000)):print('days %d to %d, late against the final clock:'%(lo,hi),'; '.join('%s %d points %.0f +- %.0f s'%((n,)+late(n,lo,hi)) for n in S if ((S[n][0]>lo)&(S[n][0]<hi)).sum()>12))
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'mean')
