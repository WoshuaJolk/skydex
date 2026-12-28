"""Rate of the tipping, controls and a search for a third star in the eclipse times"""
import sys
from af import *
from as2 import visits
def data(fn='as.csv'):
    d=load(fn);return d[~d.out].copy()
def phs(mjd,dt=0.):
    ph=((mjd-dt-T0)/P+.5)%1-.5;sec=abs((ph-PH2+.5)%1-.5)<.05;return np.where(sec,ph-(PH2-p2),ph)
Y0=2021.
# flux on a grid of (phase, tilt) for speed
TG_=np.arange(72,90.01,.1);PG=np.r_[np.linspace(-.032,.032,257)];PS=p2-1+PG
GM=np.array([flux(PG,a) for a in TG_]);GS=np.array([flux(PS,a) for a in TG_])
from scipy.interpolate import RegularGridInterpolator as RG
IM=RG((TG_,PG),GM,bounds_error=False,fill_value=1.);IS=RG((TG_,PG),GS,bounds_error=False,fill_value=1.)
def fast(mjd,edge,dt=0.):
    ph=((mjd-dt-T0)/P+.5)%1-.5;s=(ph-PH2+.5)%1-.5;tl=90-np.abs(edge);return np.where(abs(ph)<.032,IM((tl,ph)),np.where(abs(s)<.032,IS((tl,s)),1.))
def fitr(q,deg=1,p0=None,dt=0.):
    y=q.yr.values-Y0;f=lambda p:np.polyval(p[:deg+1][::-1],y);m,t,g_=q.mjd.values,q.f.values,q.sg.values
    def res(p):return (t-1+(1-fast(m,f(p),p[-2]))*p[-1]-0)/g_
    r=least_squares(res,p0 if p0 is not None else np.r_[4.5,.3,np.zeros(deg-1),0,1.][:deg+3] if deg>0 else np.r_[4.5,0,1.],loss='soft_l1',f_scale=2,x_scale=np.r_[np.full(deg+1,.1),.002,.03]);c=np.sqrt(np.diag(np.linalg.pinv(r.jac.T@r.jac))*max(1,2*r.cost/len(q)));return r,c
if __name__=='__main__':
    d=data();r1,c1=fitr(d);r0,_=fitr(d,0);r2,c2=fitr(d,2);chi=2*r1.cost/len(d)
    pr=lambda n,r,c,q:print('%-28s'%n,'edge distance in 2021.0 %.2f +- %.2f'%(r.x[0],c[0]),'rate %.3f +- %.3f deg/yr'%(r.x[1],c[1]),'depth scale %.3f'%r.x[-1],'n',len(q))
    pr('all',r1,c1,d);print('fixed tilt worse by %.0f in chi2 (scaled)'%((2*r0.cost-2*r1.cost)/chi));print('bending: %.4f +- %.4f deg/yr^2, better by %.1f'%(r2.x[2],c2[2],(2*r1.cost-2*r2.cost)/chi))
    for n,q in(('main eclipses',d[abs(d.h1)<3]),('second eclipses',d[abs(d.h2)<3]),('2016-2020',d[d.yr<2020.6]),('2020-2026',d[d.yr>=2020.6]),('V band',d[d.band=='V']),('g band',d[d.band=='g']),*[(c,d[d.camera==c]) for c in('bC','bG','bk','bo','bs')]):
        a,b=fitr(q);pr(n,a,b,q)
    g=np.random.default_rng(1);u=np.sort(d.s.unique());o=[]
    for _ in range(300):
        q=d.copy();q['yr']=d.yr-d.s+d.s.map(dict(zip(u,g.permutation(u))));o.append(fitr(q)[0].x[1])
    print('300 shuffles of the years: rate %.3f +- %.3f, largest %.3f'%(np.mean(o),np.std(o),np.max(np.abs(o))))
    y=lambda e:Y0+(e-r1.x[0])/r1.x[1];print('edge-on in %.1f'%y(0))
    e=np.arange(6,20,.02);dm=np.array([1-flux(PG,90-a).min() for a in e]);ds=np.array([1-flux(PS,90-a).min() for a in e])
    for n,D in(('main',dm),('second',ds)):print(n,'below 0.1 mag from %.1f'%y(e[np.argmax(D<1-10**-.04)]),'gone from %.1f'%y(e[np.argmax(D<=1e-6)]))
    v=lambda yr,D:-2.5*np.log10(1-np.interp(r1.x[0]+r1.x[1]*(yr-Y0),np.arange(0,20,.05),[1-flux(D,90-a).min() for a in np.arange(0,20,.05)]))
    print('model depth, visible mag, main/second:',{yy:(round(float(v(yy,PG)),2),round(float(v(yy,PS)),2)) for yy in(2016,2021,2027,2030)})
    # raw
    for lo,hi in((2015,2018),(2018,2020.6),(2020.6,2022.6),(2022.6,2024.6),(2024.6,2027)):
        k=(d.yr>=lo)&(d.yr<hi);a=d[k&(abs(d.h1)<.35)];b=d[k&(abs(d.h2)<.35)];mg=lambda x:'%.3f +- %.3f mag (n %d)'%(np.mean(x.mag-x.m0),np.std(x.mag-x.m0,ddof=1)/np.sqrt(len(x)),len(x)) if len(x)>1 else '-'
        print('raw, within 21 min of the middle, %.1f-%.1f'%(lo,hi),'main',mg(a),'second',mg(b))
