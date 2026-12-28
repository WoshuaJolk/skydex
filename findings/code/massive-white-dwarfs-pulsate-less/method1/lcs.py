# lcs.py N: compact light curves (all transits that pass the quality mask) of the stars in stars.parquet -> lc/<sample>_<k>.parquet
import sys,glob,os; R='DATA'; sys.path.insert(0,R)
import numpy as np,pandas as pd,pyarrow.parquet as pq,multiprocessing as mp
from wdsweep import dr4io
H=os.path.dirname(os.path.abspath(__file__))+'/'
KEEP=set(pd.read_parquet(H+'stars.parquet',columns=['source_id']).source_id)
def one(a):
    s,k,fn=a; o=f'{H}lc/{s}_{k}.parquet'
    if os.path.exists(o): return 0
    t=pq.read_table(fn,columns=dr4io.RAW_NEEDED,filters=[('source_id','in',KEEP)]) if False else pq.read_table(fn,columns=dr4io.RAW_NEEDED)
    if t.num_rows==0: return 0
    import pyarrow.compute as pc,pyarrow as pa
    t=t.filter(pc.is_in(t['source_id'],value_set=pa.array(list(KEEP),pa.int64())))
    if t.num_rows==0: return 0
    d=dr4io.standardise(t).drop_duplicates(['source_id','transit_id']); d=d[~d.phot_reject&np.isfinite(d.g)].sort_values(['source_id','t'],kind='stable')
    e=lambda x:(1.0857/np.clip(x.astype('float64'),1e-3,None)).astype('float32')
    q=pd.DataFrame(dict(source_id=d.source_id.values,t=d.t.values,g=d.g.values.astype('float32'),eg=e(d.g_foe.values),bp=np.where(d.bp_reject,np.nan,d.bp).astype('float32'),ebp=e(d.bp_foe.values),rp=np.where(d.rp_reject,np.nan,d.rp).astype('float32'),erp=e(d.rp_foe.values),nobs=d.g_n_obs.values,fov=d.fov.values))
    q.to_parquet(o); return q.source_id.nunique()
if __name__=='__main__':
    J=[(s,k,f) for s in ('A','B','Cfaint') for k,f in enumerate(sorted(glob.glob(f'{R}/data/dr4/epoch_{s}/part-*.parquet')))]; n=0; print(len(J),'parts',flush=True)
    with mp.get_context('fork').Pool(int(sys.argv[1]),maxtasksperchild=40) as X:
        for k,a in enumerate(X.imap_unordered(one,J)):
            n+=a
            if k%100==0: print(k,n,flush=True)
    print('DONE',n)
