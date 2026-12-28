"""Third star from the Gaia light centre: position of the pair relative to the third star, its motion, and how hard the third star can pull on the pair."""
from data import *
fl_=.06;w=1/np.hypot(g['s'],fl_);S,C=np.sin(g['psi']),np.cos(g['psi']);u=1/g['F']-1;t=g['t'];B=orbit.base;n=len(t)
A3=np.c_[B(g,3),S*u,C*u,S*u*t,C*u*t];A4=np.c_[A3,S*u*t*t,C*u*t*t]
print('extra noise .06 mas; %d passes %.1f-%.1f'%(n,t.min()+2017.5,t.max()+2017.5))
for nm,A in(('no third star, free curved path',B(g,3)),('fixed third star',A3[:,:11]),('moving third star',A3),('moving on a curve',A4)):print('%-34s chi2 %.0f, parameters %d'%(nm,orbit.lsq(A,g['y'],w)[1],A.shape[1]))
R=np.random.default_rng(1);bs=[]
for A in(A3,A4):
    q=[]
    for _ in range(3000):i=R.integers(0,n,n);q.append(np.linalg.lstsq((A*w[:,None])[i],(g['y']*w)[i],rcond=None)[0][9:])
    bs.append(np.array(q))
p=bs[0];print('F3 x separation E,N (mas):',np.median(-p[:,:2],0).round(2),p[:,:2].std(0).round(2),' motion (mas/yr):',np.median(-p[:,2:],0).round(2),p[:,2:].std(0).round(2))
d=np.hypot(p[:,0],p[:,1]);print('F3 x separation 2017.5: %.1f +- %.1f mas'%(np.median(d),d.std()))
print('halves:');
for k in(t<0,t>=0):
    q=orbit.lsq(np.c_[B(g,2),S*u,C*u][k],g['y'][k],w[k])[0][7:];print('  %.1f: F3 x sep = E %.1f N %.1f, length %.1f mas, angle %.0f'%(t[k].mean()+2017.5,-q[0],-q[1],np.hypot(*q),np.degrees(np.arctan2(-q[0],-q[1]))%360))
sh=[]
for _ in range(500):
    v=R.permutation(u);sh.append(orbit.lsq(np.c_[B(g,3),S*v,C*v,S*v*t,C*v*t],g['y'],w)[1])
print('brightness values shuffled between passes: best chi2 of 500 = %.0f'%min(sh))
for F3 in(.3,.5,.7,.8):
    o=[]
    for y in(2014.8,2016,2017.5,2019):
        for q,c in((bs[0],0),(bs[1],1)):
            T=y-2017.5;r=np.hypot(q[:,0]+q[:,2]*T+(q[:,4]*T*T if c else 0),q[:,1]+q[:,3]*T+(q[:,5]*T*T if c else 0))/F3/1.65;o.append((np.median(r),np.quantile(r,.00135)))
    print('F3 %.1f separation on the sky (au) 2014.8/2016/2017.5/2019, straight then curved:'%F3,' '.join('%.0f(>%.0f)'%x for x in o))
G=6.674e-11*1.989e30/1.496e11**2*3.156e7/1e3
for F3,m3 in((.8,2.5),(.8,1.6),(.6,1.4)):
    m=1e9;Q=[]
    for q,c in((bs[0],0),(bs[1],1)):
        for y in(2014.8,):
            T=y-2017.5;r=np.hypot(q[:,0]+q[:,2]*T+(q[:,4]*T*T if c else 0),q[:,1]+q[:,3]*T+(q[:,5]*T*T if c else 0))/F3/1.65;Q.append((.3849*G*m3/np.median(r)**2,.3849*G*m3/np.quantile(r,.00135)**2))
    print('strongest possible pull along our line of sight, 2014.8, F3 %.1f, third star %.1f suns:'%(F3,m3),' '.join('%.2f (3 sigma %.2f)'%x for x in Q),'km/s/yr')
o=oc.dropna(subset=['btjd','oc_min']);y=2000+(o.btjd+2457000-2451545)/365.25;v=o.oc_min.values;e=np.hypot(o.err_min.values,.7)
# the least abrupt change that fits 2010.5-2020: steady rate, constant acceleration for D years, steady rate
k=((y>2010.3)&(y<2020)).values;yy=y.values[k];vv=v[k];ee=e[k]
def f(t0,D):
    z=np.clip(yy-t0,0,None);r=np.where(z<D,z*z/2/D,z-D/2);A=np.c_[np.ones(len(yy)),yy-2013,r];q=np.linalg.lstsq(A/ee[:,None],vv/ee,rcond=None)[0];return (((vv-A@q)/ee)**2).sum(),q
for D in(.1,.5,1,1.5,2,3,4,6):
    c,q,t0=min(((*f(t0,D),t0) for t0 in np.arange(2008,2015,.05)),key=lambda x:x[0]);print('change spread over %.1f yr: chi2 %.1f (n %d), start %.1f, step %.1f min/yr = %.1f km/s -> pull %.1f km/s/yr'%(D,c,len(yy),t0,q[2],q[2]*60*299792.458/3.156e7,q[2]*.57/D))
