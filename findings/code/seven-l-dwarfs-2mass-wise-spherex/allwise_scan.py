"""Scan the public AllWISE parquet copy on S3 (about 750 million rows) for red sources displaced from their 2MASS position.
Writes one parquet file per 256 sky cells to allwise_scan/."""
import numpy as np, pandas as pd, time, os
import pyarrow.fs as pafs, pyarrow.parquet as pq, pyarrow.compute as pc, pyarrow as pa
from concurrent.futures import ThreadPoolExecutor
D="allwise_scan"; os.makedirs(D,exist_ok=True)
fs=pafs.S3FileSystem(anonymous=True,region="us-west-2")
root="nasa-irsa-wise/wise/allwise/catalogs/p3as_psd/healpix_k5/wise-allwise.parquet"
COL=["designation","ra","dec","glon","glat","w1mpro","w1sigmpro","w2mpro","w2sigmpro","w3mpro","w3snr","w4snr","cc_flags","ext_flg","ph_qual","nb","na","w1rchi2","r_2mass","pa_2mass","n_2mass","j_m_2mass","j_msig_2mass","h_m_2mass","h_msig_2mass","k_m_2mass","k_msig_2mass","w1mjdmean"]
def part(k5):
    f=f"{root}/healpix_k0={k5//1024}/healpix_k5={k5}/part0.snappy.parquet"
    for i in range(5):
        try: t=pq.read_table(f,filesystem=fs,columns=COL,partitioning=None); break
        except Exception as e: err=e; time.sleep(1+2*i)
    else: return k5,-1,None
    C=pc.subtract(t["w1mpro"],t["w2mpro"]); JW=pc.subtract(t["j_m_2mass"],t["w2mpro"]); JK=pc.subtract(t["j_m_2mass"],t["k_m_2mass"])
    m=pc.and_(pc.and_(pc.and_(pc.greater(C,0.15),pc.less(t["w1mpro"],14.9)),pc.and_(pc.greater(t["r_2mass"],0.5),pc.greater(JW,2.0))),pc.greater(JK,0.9))
    return k5,t.num_rows,t.filter(m)
t0=time.time(); fail=[]; tot=0
for s in range(0,12288,256):
    f=f"{D}/{s:05d}.parquet"
    if os.path.exists(f): continue
    with ThreadPoolExecutor(20) as ex: x=list(ex.map(part,range(s,s+256)))
    bad=[a[0] for a in x if a[1]<0]; fail+=bad
    if not bad: pq.write_table(pa.concat_tables([a[2] for a in x]),f)
    tot+=sum(a[1] for a in x if a[1]>0); print(s,tot,round(time.time()-t0),bad[:3],flush=True)
print("done",fail)
