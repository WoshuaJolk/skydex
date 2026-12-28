"""Gaia visits in dips, limit on a wave at the dip period, quiet-run chance, velocities, brightness for colour"""
import pandas as pd
from dip import *
rng=np.random.default_rng(2)
g=pd.read_csv('ep/594482164495322496.csv').dropna(subset=['g_flux']);g['t']=g.mjd-56999.5;g['h']=(((g.t-T0)/P+.5)%1-.5)*P*24;g['g']=g.g_flux/g.g_flux.median();R=[]
for i in g.index:
    o=g[(abs(g.t-g.t[i])<1.2)&(abs(g.h)>.75)&(g.index!=i)]
    if len(o)>=3:R.append((g.t[i],g.h[i],100*(o.g.median()-g.g[i]),len(o)))
R=np.array(R);f=abs(R[:,1])>.75;s=R[f,2].std();print('Gaia, visits with 3+ neighbours out of dips: scatter %.3f %% of %d'%(s,f.sum()));I=R[abs(R[:,1])<.35]
for r in I:print('  day %.2f (%.2f) h %+.2f depth %+.3f +- %.3f %%'%(r[0],2014+(r[0]+341.5)/365.25,r[1],r[2],s))
print('  mean of %d: %+.3f +- %.3f %%'%(len(I),I[:,2].mean(),s/len(I)**.5))
print('wave at the dip period and its half, amplitude in %, and 99% level at nearby periods')
for S in EX:
    t,f,_=light(S);h=(((t-T0)/P+.5)%1-.5)*P*24;k=abs(h)>.65;seg=np.r_[0,np.cumsum(np.diff(t)>1.)];T_=t-t.mean();W=1/.434618
    # slow changes: sines up to 1.2 per day and a line per block
    n=int((t[-1]-t[0])*1.2*2);L=np.arange(1,n//2)/(t[-1]-t[0]);A0=np.c_[(seg[:,None]==np.unique(seg)).astype(float),*[z(2*np.pi*L[None]*t[:,None]) for z in(np.sin,np.cos)]][k];o=[]
    def am(fr):
        A=np.c_[A0,np.cos(2*np.pi*fr*t[k]),np.sin(2*np.pi*fr*t[k])];c=np.linalg.lstsq(A,f[k],rcond=1e-8)[0];return 100*np.hypot(c[-1],c[-2])
    fr=W*np.r_[np.linspace(.75,.94,25),np.linspace(1.06,1.3,25)];N=[am(x) for x in fr];N2=[am(2*x) for x in fr];print('  S%d: %.4f (99%%: %.4f) half %.4f (%.4f)'%(S,am(W),np.percentile(N,99),am(2*W),np.percentile(N2,99)))
t,f,b=light(34);D=meas(t,f,10)[:,1];best=lambda D:np.array([(D.mean()-np.convolve(D,np.ones(m)/m,'valid').min())*m**.5 for m in range(4,16)]).max();q=best(D);print('quiet run, any length 4-15: chance %.5f'%np.mean([best(rng.permutation(D))>=q for _ in range(20000)]))
v=pd.read_csv('rv_594482164495322496.csv');v=v[v.rv_validity_flag.astype(str)=='True'];tv=v.obs_time_rv.values-1802.5;y=v.radial_velocity.values;e=np.hypot(v.radial_velocity_error,.5).values
print('velocities %d, median %.2f, scatter %.2f, error %.2f, chi2 const %.0f'%(len(v),np.median(y),y.std(),np.median(e),(((y-np.average(y,weights=e**-2))/e)**2).sum()))
def K(p):
    A=np.c_[np.ones(len(y)),np.cos(2*np.pi*(tv-T0)/p),np.sin(2*np.pi*(tv-T0)/p)]/e[:,None];C=np.linalg.inv(A.T@A);c=C@A.T@(y/e);return np.hypot(c[1],c[2]),np.sqrt((C[1,1]+C[2,2])/2)
for p in(P,2*P):print('  half-range at %.4f d: %.2f +- %.2f km/s; vbroad median %.1f'%(p,*K(p),v.vbroad.median()))
print('absolute G %.2f'%(13.000878+5*np.log10(8.7567/100)))
print('injected wave of 0.03%, found in each sector (three phases):')
for S in EX:
    t,f,_=light(S);h=(((t-T0)/P+.5)%1-.5)*P*24;k=abs(h)>.65;seg=np.r_[0,np.cumsum(np.diff(t)>1.)];n=int((t[-1]-t[0])*1.2*2);L=np.arange(1,n//2)/(t[-1]-t[0]);A0=np.c_[(seg[:,None]==np.unique(seg)).astype(float),*[z(2*np.pi*L[None]*t[:,None]) for z in(np.sin,np.cos)]][k];o=[]
    for ph in(0,2,4):
        y=(f*(1+3e-4*np.cos(2*np.pi*t/P+ph)))[k];A=np.c_[A0,np.cos(2*np.pi*t[k]/P),np.sin(2*np.pi*t[k]/P)];c=np.linalg.lstsq(A,y,rcond=1e-8)[0];o.append(100*np.hypot(c[-1],c[-2]))
    print('  S%d'%S,np.round(o,4))
