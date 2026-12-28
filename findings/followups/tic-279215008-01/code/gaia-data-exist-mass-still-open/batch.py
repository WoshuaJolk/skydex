"""K of every star in all.csv on its own transit clock (circular orbit), and on 40 wrong clocks"""
from joint import *;import pandas as pd,os,zlib
from multiprocessing import Pool
from types import SimpleNamespace as NS
def one(q):
    if not os.path.exists(f'npz/{q.id}.npz'):return None
    b=None
    try:
        for t in (TP if q.teff<5700 else ('HD69830','HD9826','HD128167')):
            z=S(q.id,t,0);r=fit(z,q.P,q.T0)
            if b is None or r['gain']>b[0]['gain']:b=(r,t,0,z)
        for w in(10,25,50):
            z=S(q.id,b[1],w);r=fit(z,q.P,q.T0)
            if r['gain']>b[0]['gain']:b=(r,b[1],w,z)
        r,t,w,z=b;g=np.arange(r['gam']-60,r['gam']+60.1,2.);R=np.random.default_rng(zlib.crc32(q.id.encode()));A=[]
        for _ in range(40):
            f=fit(z,q.P*R.uniform(.7,1.4),R.uniform(3000,3010),g=g);A.append((f['mu'],f['mu']/f['sd']))
        A=np.array(A);h=np.flatnonzero(z.good);e=[fit(z,q.P,q.T0,use=h[i::2],g=g) for i in(0,1)]
        return dict(name=q.name_,id=q.id,set=q.set,P=q.P,mag=q.mag,M=q.mass,lim=q.lim,grade=q.grade,Ktrue=q.Ktrue,K=round(r['mu'],2),sd=round(r['sd'],2),rnd=round(A[:,0].std(),2),rndz=round((A[:,1]**2).mean()**.5,2),gam=r['gam'],S=round(r['S'],2),gain=round(r['gain']),n=r['n'],pat=t,blur=w,h0=round(e[0]['mu'],1),s0=round(e[0]['sd'],1),h1=round(e[1]['mu'],1),s1=round(e[1]['sd'],1))
    except Exception as x:return dict(name=q.name_,id=q.id,set=q.set,pat=repr(x)[:60])
if __name__=='__main__':
    x=pd.read_csv('all.csv',dtype={'id':str}).rename(columns={'name':'name_'})
    Q=[NS(**d) for d in x.to_dict('records')];R=[]
    with Pool(9) as p:
        for r in p.imap_unordered(one,Q,1):
            if r:R.append(r);pd.DataFrame(R).to_csv('res.csv',index=False)
    print(len(R),'done')
