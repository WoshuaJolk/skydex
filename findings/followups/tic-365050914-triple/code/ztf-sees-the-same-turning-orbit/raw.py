"""No model: light lost near mid-eclipse in early and late years; the neighbour; Gaia as a blind test"""
from zfit import *
from scipy.optimize import least_squares
z,r=prep(ztf());ph=((z.t-T0)/P+.25)%1-.25;z['h1']=ph*P*24;z['h2']=(ph-PH2)*P*24
out=(abs(z.h1)>1.7)&(abs(z.h2)>1.7)
z['lv']=[np.median(z.f[(z.oid==o)&(abs(z.yr-y)<.6)&out]) for o,y in zip(z.oid,z.yr)]
for b in 'gr':
    for nm,h in(('main','h1'),('second','h2')):
        o=[]
        for lo,hi in((2018,2020),(2020,2022),(2022,2024),(2024,2026)):
            k=(z.b==b)&(abs(z[h])<.3)&(z.yr>=lo)&(z.yr<hi);v=100*(1-z.f[k]/z.lv[k]);o.append('%d-%d: %.1f +- %.1f (n %d)'%(lo,hi-1,v.mean(),v.std(ddof=1)/np.sqrt(len(v)),len(v)))
        print(b,nm,'light lost % within 18 min of the middle:',' | '.join(o))
a=fit(z,'slope',P0+[-.0031])
for y in(2018.6,2025.5):
    print('fit, main eclipse at middle',y,{b:round(float(100*(1-curve(np.array([T0]),np.array([a.x[5]+a.x[6]*(y-2021.5)]),a.x[0],a.x[1],a.x[2+j],b)[0])),1) for j,b in enumerate('gri')})
n=ztf('nbr.csv');ph=((n.t-T0)/P+.25)%1-.25
for b in 'gr':
    k=(n.b==b)&(abs(ph)*P*24<.5);q=(n.b==b)&(abs(ph)*P*24>1.7);print('neighbour',b,'mag %.2f'%n.mag[n.b==b].median(),'light lost in main eclipses %.2f%% +- %.2f (n %d)'%(100*(1-n.f[k].mean()/n.f[q].mean()),100*n.f[k].std()/np.sqrt(k.sum()),k.sum()))
# Gaia visits, blind: shape and turn from ZTF, only level, spot waves and light share of B free
g=pd.read_csv('ep/2188705511456309120.csv');g=g.dropna(subset=['g_flux']);t=g.mjd.values-56999.5   # visit times are already barycentric
f=g.g_flux.values/np.median(g.g_flux);UD['G']=UD['r'];y=2014+(t+341.5)/365.25;tr=np.load('tracks.npz')
def rs(c,cur):
    lb=c[0];M=curve(t,cur,a.x[0],a.x[1],lb,'G');s=2*np.pi*t/P;A=np.array([np.ones(len(t)),np.cos(s),np.sin(s),np.cos(2*s),np.sin(2*s),(y-2017)]).T;R=f/M;co=np.linalg.lstsq(A,R,rcond=None)[0];return np.r_[(R-A@co)*M*100,(lb-.40)/.06],M
hh=((t-T0)/P+.25)%1-.25;ec=np.minimum(abs(hh),abs(hh-PH2))*P*24<1.6;print('Gaia visits',len(t),'in eclipse',ec.sum(),'years %.1f to %.1f'%(y.min(),y.max()))
for nm,cur in(('ZTF turn',abs(a.x[5]+a.x[6]*(y-2021.5))),('entry model',np.interp(t,tr['co_rotating_t'],tr['co_rotating_c'])),('fixed at 2021.5',np.full(len(t),abs(a.x[5]))),('fixed at 2025',np.full(len(t),abs(a.x[5]+a.x[6]*3.5)))):
    q=least_squares(lambda c:rs(c,cur)[0],[.4]);R_,M=rs(q.x,cur);print('Gaia, %-16s'%nm,'scatter all %.2f%%'%np.std(R_[:-1]),'in eclipse %.2f%%'%np.sqrt(np.mean(R_[:-1][ec]**2)),'light share B %.2f'%q.x[0])
