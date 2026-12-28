"""Selected stars: every line pattern, visits left out, wrong clocks, oval orbits, mass limits (negative K counts as zero)"""
from joint import *;import pandas as pd
from kep2 import basis
from multiprocessing import Pool
A=pd.read_csv('all.csv',dtype={'id':str}).set_index('name');D=pd.read_csv('dres.csv',dtype={'id':str}).set_index('name');MJ=.00095459
def Km(m,M,P,e=0):return 212.9*m/(M+m)**(2/3)*P**(-1/3)/(1-e*e)**.5
def run(n):
    a,d=A.loc[n],D.loc[n];o=['%s: K %.1f +- %.1f (raw %.1f), %d spectra; 0.08 Suns would give %.1f, 13 Jupiters %.1f'%(n,d.K,d.err,d.sd,d.n,Km(.08,a.mass,a.P),Km(13*MJ,a.mass,a.P))]
    v=[]
    for t in('HD69830','HD192310','HD189733','HD32147','HD219134'):
        for w in(0,15):v.append(fit(S(a.id,t,w),a.P,a.T0)['mu'])
    o.append('   five patterns, two widths: K %.1f .. %.1f'%(min(v),max(v)))
    z=S(a.id,d['pat'],int(d.blur));r=fit(z,a.P,a.T0);g=np.arange(r['gam']-60,r['gam']+61,2.);u=np.flatnonzero(z.good);m=[fit(z,a.P,a.T0,use=np.delete(u,k),g=g)['mu'] for k in range(len(u))];o.append('   one visit left out: K %.1f .. %.1f'%(min(m),max(m)))
    R=np.random.default_rng(4);x=np.array([fit(z,a.P*R.uniform(.7,1.4),R.uniform(3000,3010),g=g)['mu'] for _ in range(200)]);o.append('   200 wrong clocks: spread %.1f; as high as the real one: %.1f%%, as low: %.1f%%'%(x.std(),100*(x>=r['mu']).mean(),100*(x<=r['mu']).mean()))
    m=np.arange(0,.4005,.001);f=d.err/d.sd;kk=max(d.K,0);l=np.exp(-.5*((kk-Km(m,a.mass,a.P))/d.err)**2);c=np.cumsum(l)/l.sum();o.append('   round orbit: mass below %.0f (95%%) and %.0f (99.7%%) Jupiters'%tuple(m[np.searchsorted(c,q)]/MJ for q in(.95,.997)))
    g=np.arange(r['gam']-30,r['gam']+31,2.);L=np.zeros(len(m));b=0
    for e in(0,.1,.2,.3):
        for w in(np.radians(np.arange(0,360,45)) if e else(0,)):
            q,_=z.gain(basis(z.T,a.T0,a.P,e,w),Km(m,a.mass,a.P,e),g);b=max(b,q.max());L+=np.exp((q-r['gain'])/2/f**2).sum(1)/(8 if e else 1)
    c=np.cumsum(L)/L.sum();o.append('   oval orbits to 0.3 allowed: below %.0f (95%%) and %.0f (99.7%%)'%tuple(m[np.searchsorted(c,q)]/MJ for q in(.95,.997)));return o
if __name__=='__main__':
    with Pool(5) as p:
        for o in p.imap(run,['tic-325018789-01','tic-285094190-01','tic-308544372-01','tic-279215008-01','tic-339398136-01'],1):print('\n'.join(o),flush=True)
