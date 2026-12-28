import sys,numpy as np,pandas as pd,os,pickle
from multiprocessing import Pool
from orbfit import *
A=pd.read_csv('all.csv',dtype={'id':str,'flags':str})
def job(i):
    q=A.iloc[i];s=A.id[i]
    if not os.path.exists(f'npz/{s}.npz'):return None
    rng=np.random.default_rng(int(s)%2**31);b=None
    for t in ('HD69830','HD192310','HD189733','HD32147','HD219134'):   # pattern with the most line signal
        for blur in (0,15):
            z1=S(s,t,blur);r1=fit(z1,kep(z1.T,q.period,q.eccentricity,q.t_periastron,q.arg_periastron))
            if b is None or r1['gain']>b[0]['gain']:b=(r1,z1,t,blur)
    r,z,pat,blur=b
    w=[]
    for _ in range(40):   # wrong clocks: same visits and same curve, visits dealt out in random order
        ph=kep(z.T,q.period,q.eccentricity,q.t_periastron,q.arg_periastron);f=fit(z,rng.permutation(ph));w.append((f['K'],f['gain']-f['gain0'],f['gain']))
    w=np.array(w);kp=q.Kp;return dict(id=s,set=q.set,G=q.phot_g_mean_mag,teff=q.teff,P=q.period,Kp=kp,n=r['n'],K=r['K'],mu=r['mu'],sd=r['sd'],S=r['S'],gam=r['gam'],gain=r['gain'],imp=r['gain']-r['gain0'],plus=at(r['prof'],kp),minus=at(r['prof'],-kp),zero=at(r['prof'],0),wsd=1.4826*np.median(abs(w[:,0])),wmax=w[:,1].max(),w90=np.quantile(w[:,1],.9),wgain=w[:,2].max(),rv_used=q.rv_used,pat=pat,blur=blur,prof=r['prof'])
if __name__=='__main__':
    with Pool(8) as p:r=pd.DataFrame([x for x in p.imap(job,range(len(A)),1) if x])
    r.to_pickle('res.pkl');r=r.drop(columns='prof');r.to_csv('res.csv',index=False);print(r.round(2).to_string())
