"""(1) four stars with known small stellar companions (Zhou et al. 2014); (2) the two stand-out survey stars with every line pattern, oval orbits, and leaving visits out"""
from joint import *;import pandas as pd
from kep2 import basis
from pull import one as pull
from concurrent.futures import ThreadPoolExecutor
A=[('HATS550-016','4893936842328126848',2.051811,-1895.714,17.7),('HATS551-019','2915251318936591488',4.68681,-1525.821,18.4),('HATS551-021','2908949468042142208',3.63637,-1912.574,16.3),('HATS553-001','2937994579521767552',3.80405,-1906.437,20.9)]
if __name__=='__main__':
    with ThreadPoolExecutor(4) as t:print(list(t.map(pull,[a[1] for a in A])))
    for n,s,P,T0,K in A:
        b=max((fit(S(s,t,w),P,T0)|dict(t=t,w=w) for t in('HD69830','HD9826','HD128167') for w in(0,10,25)),key=lambda r:r['gain']);print('%s known K %.1f found %.1f +- %.1f strength %.2f gain %.0f %s blur %d'%(n,K,b['mu'],b['sd'],b['S'],b['gain'],b['t'],b['w']))
    q=pd.read_csv('pop.csv',dtype={'id':str}).set_index('name');al=pd.read_csv('all.csv',dtype={'id':str}).set_index('name')
    for n in('Ogiebo-31','Ogiebo-87'):
        i,P,T0=q.id[n],q.P[n],al.T0[n];print(n,'small star would give',round(q.Kstar[n],1))
        for t in('HD69830','HD192310','HD189733','HD32147','HD9826'):
            for w in(0,25):r=fit(S(i,t,w),P,T0);print('   %s blur %d: K %.1f +- %.1f gain %.0f'%(t,w,r['mu'],r['sd'],r['gain']))
        z=S(i,q['pat'][n],int(q.blur[n]));r=fit(z,P,T0);g=np.arange(r['gam']-60,r['gam']+61,2.);u=np.flatnonzero(z.good);m=[fit(z,P,T0,use=np.delete(u,k),g=g)['mu'] for k in range(len(u))];print('   leave one visit out: K %.1f .. %.1f'%(min(m),max(m)),'visits',len(u))
        R=np.random.default_rng(3);x=np.array([fit(z,R.uniform(1,4),R.uniform(3000,3010),g=g)['mu'] for _ in range(300)]);print('   300 wrong clocks: share with K at least as high %.3f, spread %.1f'%((x>=r['mu']).mean(),x.std()))
        a,_=z.gain(shape(z.T,P,T0),KG,g);print('   chi2: K=0 worse by %.1f; small star worse by %.1f'%(a.max()-a[abs(KG).argmin()].max(),a.max()-a[abs(KG-q.Kstar[n]).argmin()].max()),'K>0 side only')
