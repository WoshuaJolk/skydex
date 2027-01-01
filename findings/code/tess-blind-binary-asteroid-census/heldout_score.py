import os
import sys,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep,blind
tests=[('2736','42',18.787),('2736','62',18.787),('10400','22',29.67),('10400','92',29.67),('2419','70',20.56),('2419','91',20.56)]
res={}
for num,s,P in tests:
    f=f'data/lc/{num}_s{s}.npz'
    d,why=blind.prep(f,rep.sp.get(num))
    if d is None: res[f'{num}_s{s}']=dict(status='UNTESTABLE',why=why); print(num,s,'UNTESTABLE',why); continue
    t,r,Ps,sd=d; T=t.max()-t.min()
    q=rep.targeted(f,num,P)
    r_=dict(status='PASS' if q and q['Sjk']>=4 else ('UNTESTABLE' if q is None else 'FAIL'),days=float(T),sd=float(sd),spin_fit_h=float(Ps),**({k:q[k] for k in ('P','S','Sjk')} if q else {}))
    if num=='2736' and s=='42':
        Pd=18.787/24; T0=2493.0877; ph=((t-T0)/Pd)%1; g=np.linspace(0,1,400,endpoint=False)
        prof=np.array([r[np.abs(((ph-x+.5)%1)-.5)<0.03].mean() for x in g])
        f1=g[int(np.argmax(prof))]; off=(((f1+.5)%1)-.5)*18.787
        # the other dip
        m2=np.abs(((g-f1+.5)%1)-.5)>0.25; f2=g[m2][int(np.argmax(prof[m2]))]
        r_.update(deeper_dip_offset_h=float(off),depth1=float(prof.max()),depth2=float(prof[m2].max()),
                  other_dip_offset_from_half_h=float((((f2-f1-0.5)+.5)%1-.5)*18.787))
        np.savez('ops42_fold.npz',ph=ph,r=r)
    res[f'{num}_s{s}']=r_; print(num,s,r_)
json.dump(res,open('results.json','w'),indent=1)
