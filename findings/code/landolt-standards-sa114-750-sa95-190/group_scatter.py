"""Scatter in Gaia G, and how BP and RP follow it, for every star in a folder of Gaia DR4 EpochPhotometry parquet files (any selection of stars).
usage: uv run --with numpy,pandas,pyarrow python group_scatter.py FOLDER OUT.csv      The README says how standards.csv and control_stars.csv follow from its output."""
import glob, sys, numpy as np, pandas as pd, pyarrow.parquet as pq
D=sys.argv[1]; out=[]
rs=lambda x: 1.4826*np.median(abs(x-np.median(x))) if len(x) else np.nan
for f in sorted(glob.glob(D+'/*.parquet')):
    pf=pq.ParquetFile(f); d=pf.read(columns=['source_id','g_obs_time','g_mag','bp_mag','rp_mag','g_n_obs','phot_ccd_proc_flags'],use_threads=False).to_pandas()
    W=np.array([np.zeros(12,int) if x is None else np.asarray(x) for x in d.phot_ccd_proc_flags]); d['nbad']=((W[:,:10]&0x110)!=0).sum(1); d['fb']=W[:,10]; d['fr']=W[:,11]
    d=d[(d.g_n_obs>=3)&np.isfinite(d.g_mag)&(d.nbad==0)]
    for i,x in d.groupby('source_id'):
        x=x.drop_duplicates('g_obs_time'); g=1e3*x.g_mag.values.astype(float); b=np.where((x.fb&0x2028)==0,1e3*x.bp_mag.values.astype(float),np.nan); r=np.where((x.fr&0x2028)==0,1e3*x.rp_mag.values.astype(float),np.nan); o=dict(source_id=i,n=len(x),G=np.median(g)/1e3,sG=rs(g))
        for k,v in(('b',b),('r',r)):
            m=np.isfinite(v)
            if m.sum()>=15:
                a,c=g[m],v[m]; lo=lambda z: np.clip(z-np.median(z),-6*rs(z),6*rs(z)); a,c=lo(a),lo(c); o['c'+k]=np.corrcoef(a,c)[0,1]; o['s'+k]=(a@c)/(a@a); o['n'+k]=m.sum()
        out.append(o)
    print(f[-22:],len(out),flush=True)
pd.DataFrame(out).to_csv(sys.argv[2],index=False)
