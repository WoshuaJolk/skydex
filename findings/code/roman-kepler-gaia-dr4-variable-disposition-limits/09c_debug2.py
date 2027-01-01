import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
P=pd.read_parquet(os.path.join(OUT,"v1_points_good.parquet"))
P["blk"]=(P.tR>2026.81).astype(int)
bm=P.groupby(["idx","blk"]).mag.median().unstack().dropna()
snr=P.groupby("idx").snr.min()
df=pd.DataFrame({"diff":bm[1]-bm[0],"mag0":bm[0],"snrmin":snr.reindex(bm.index)})
for lab,m in [("snrmin>100",df.snrmin>100),("snrmin 20-100",(df.snrmin>=20)&(df.snrmin<=100)),("snrmin 5-20",(df.snrmin>=5)&(df.snrmin<20)),("mag0<18",df.mag0<18),("mag0 18-20",(df.mag0>=18)&(df.mag0<20)),("mag0>=20",df.mag0>=20)]:
    d=df[m]; print(f"{lab}: n={len(d)} median diff={d['diff'].median():.4f} MADstd={1.4826*np.median(np.abs(d['diff']-d['diff'].median())):.4f} p90|diff|={np.percentile(np.abs(d['diff']),90):.3f}")
# per-ie offsets both-block alternating, properly diagnosed
B=P[P.idx.isin(set(bm.index.tolist()))].copy()
ieblk=B.groupby("ie").blk.first()
print(f"both-block points={len(B)} ie covered={B.ie.nunique()} of 988; Oct ie={int((ieblk==0).sum())} Nov ie={int((ieblk==1).sum())}")
off=pd.Series(0.0,index=sorted(B.ie.unique()))
for it in range(4):
    B["mc"]=B.mag-B.ie.map(off); obj=B.groupby("idx").mc.median(); B["objmag"]=B.idx.map(obj)
    new=(B.mag-B.objmag).groupby(B.ie).median(); new=new-new.median()
    print(f"iter{it} Oct off median={new[ieblk==0].median():.4f} (n={(ieblk==0).sum()}) Nov off median={new[ieblk==1].median():.4f} off_std={new.std():.4f} maxOct={new[ieblk==0].max():.3f} minOct={new[ieblk==0].min():.3f}")
    off=new
B["mag_corr"]=B.mag-B.ie.map(off)
bm2=B.groupby(["idx","blk"]).mag_corr.median().unstack().dropna()
d2=bm2[1]-bm2[0]; print(f"after per-ie corr: median diff={d2.median():.4f} MADstd={1.4826*np.median(np.abs(d2-d2.median())):.4f} p90|d|={np.percentile(np.abs(d2),90):.3f}")
d2s=d2.copy(); sn2=snr.reindex(d2.index)
for lab,m in [("snrmin>100",sn2>100),("snrmin 20-100",(sn2>=20)&(sn2<=100)),("snrmin 5-20",(sn2>=5)&(sn2<20))]:
    dd=d2[m.values if hasattr(m,'values') else m]; print(f" corr {lab}: n={len(dd)} median={dd.median():.4f} MADstd={1.4826*np.median(np.abs(dd-dd.median())):.4f}")
off.to_csv(os.path.join(OUT,"ensemble_offsets_ie_bothblock.csv"),index_label="ie",header=["offset_mag"])
print("DEBUG2 DONE")
