import pandas as pd
import numpy as np
from pathlib import Path
from scipy.optimize import least_squares
P=22.22255
T=613.6696
EB=2.967463
E0=2362.8832
refs=["5931795142417910272","5931795108058183424","5931795073698435200","5931790057175758464","5931795314216643968"]
neighbor=["5931795996986100096","5931796001411444736","5931796001411449216","5931795245497169280"]
def raw(f):
    a=pd.read_csv(f,comment='#')
    assert not a.duplicated(['camera','image_num']).any()
    a=a[(a.quality==0)&np.isfinite(a.flux)&(a.flux_err>0)].copy()
    u=a.groupby(['camera','band','field']).flux.transform('median')
    a['val']=a.flux/u
    a['err']=a.flux_err/u
    return a
def load():
    a=raw('asas.csv')
    keys=['camera','image_num']
    for i,s in enumerate(refs+neighbor):
        aux=raw(f'as{s}.csv')
        a=a.merge(aux[keys+['val']].rename(columns={'val':f'n{i}'}),how='left',on=keys,validate='1:1')
    cols=['n'+str(i) for i in range(len(refs))]
    a['ref']=a[cols].median(axis=1)
    a['nref']=a[cols].count(axis=1)
    a['t']=a.bjd-2457000
    return a.sort_values('t').reset_index(drop=True)
def wrap(a,p):
    return (a+p/2)%p-p/2
def model(t,p,h):
    ang=2*np.pi*(t[:,None])/p*np.arange(1,h+1)
    return np.column_stack([np.sin(ang),np.cos(ang)])
def select(a,exclude=.17):
    return a[(a.nref>=3)&(abs(wrap(a.t-E0,EB))>exclude)&a.ref.between(.5,1.5)].copy()
def residual(a,y='val',correct=True,h=3,p=P,t0=T):
    t=a.t.to_numpy()
    f=a[y].to_numpy()
    if correct:f=f/a.ref.to_numpy()
    dt=wrap(t-t0,p)
    # Mask a generous interval around each prediction when training the baseline.
    k=(abs(dt)>.85)&np.isfinite(f)
    b=np.column_stack([np.ones(len(t)),model(t-t0,p,h),model(t-E0,EB*2,3)])
    c=least_squares(lambda v:(f[k]-b[k]@v),np.r_[1.,np.zeros(b.shape[1]-1)],loss='soft_l1',f_scale=.05).x
    return f-b@c
def process(a,col='val',correct=True,h=3,p=P,t0=T,mask=.17):
    a=select(a,mask)
    a['res']=a.groupby(['camera','band'],sort=False)[col].transform(lambda y: residual(a.loc[y.index],col,correct,h,p,t0))
    a['cycle']=np.rint((a.t-t0)/p).astype(int)
    a['dt']=wrap(a.t-t0,p)
    return a
def group(a,w=.25):
    return a[a.dt.abs()<=w].groupby('cycle').res.median().dropna()

def reduced():
    a=load()
    x=process(a)
    rows=[]
    for label in ['val','ref']+['n'+str(i) for i in range(9)]:
        r=process(a,label,False)
        vals=group(r)
        rows.append([label,len(vals),vals.median(),(vals<0).sum()])
    for name,h,mask in [('two_harmonics',2,.17),('four_harmonics',4,.17),('wider_mask',3,.23)]:
        vals=group(process(a,h=h,mask=mask))
        rows.append([name,len(vals),vals.median(),(vals<0).sum()])
    res=process(a,'n7',False)
    x['v518']=res.res
    # Check sensitivity to a linear term for V518 Nor trained outside eclipse.
    x['clean']=np.nan
    for key,r in x.groupby('camera'):
        k=r.v518.notna() & (abs(r.dt)>.85)
        u=r.loc[k]
        coeff=least_squares(lambda v:u.res.to_numpy()-v[0]-v[1]*u.v518.to_numpy(),[0.,0.],loss='soft_l1',f_scale=.05).x
        x.loc[r.index,'clean']=r.res-coeff[0]-coeff[1]*r.v518
    x[['t','band','camera','image_num','detected','val','err','ref','nref','res','v518','clean']].to_csv('ground.csv',index=False,float_format='%.10g')
    pd.DataFrame(rows,columns=['source','cycles','median','negative']).to_csv('ground_tests.csv',index=False,float_format='%.10g')
    phases=[]
    for offset in np.arange(-88,89)*.125:
        q=process(a,t0=T+offset)
        y=group(q)
        phases.append([offset,len(y),y.median(),(y<0).sum()])
    pd.DataFrame(phases,columns=['shift','cycles','median','negative']).to_csv('ground_phases.csv',index=False,float_format='%.10g')

if __name__=='__main__':
    reduced()
