"""Second correction: boosted trees on instrument-only columns, trained on other bodies (4 folds by body). data/cal_band.parquet -> data/cal.parquet (y1 y2 y3 corrected; y1a.. = before)"""
import numpy as np,os,sys,lightgbm as lgb,pyarrow as pa,pyarrow.parquet as pq
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; t=pq.read_table(T+'data/cal_band.parquet'); f=lambda k: t[k].to_numpy().astype(float); sid=t['sid'].to_numpy(); us,si=np.unique(sid,return_inverse=True); a=np.searchsorted(si,np.arange(len(us))); z=np.searchsorted(si,np.arange(len(us)),side='right')
bad=t['bad'].to_numpy(zero_copy_only=False)
def dm(v,m=None):
    o=np.full(len(us),0.)
    for i,(p,q) in enumerate(zip(a,z)): w=v[p:q] if m is None else v[p:q][m[p:q]]; o[i]=np.nanmedian(w) if np.isfinite(w).any() else 0
    return v-o[si]
F={k:f(k) for k in ('fov','row','epoch','bce','rce','brate','al','ac','acw','x0b','x0r','g','a1','a3','bg','rg')}; F.update({k:dm(np.clip(f(k),-3,3)) for k in ('db','dr','kb','kr')}); F['fxb']=F['x0b']%1; F['fxr']=F['x0r']%1
X=np.array(list(F.values()),np.float32).T; fold=np.random.default_rng(5).integers(0,4,len(us))[si]; mad=lambda v: 1.4826*np.nanmedian(abs(v-np.nanmedian(v))); g=F['g']; out={c:t[c] for c in t.column_names}
for k in (1,2,3):
    y=f(f'y{k}'); e=f(f'e{k}'); w=1/(e**2+0.015**2); tr=~bad&(g<17.3)&np.isfinite(y)&(abs(y)<np.maximum(6*np.hypot(e,.015),0)); pr=np.zeros(len(y)); gain=0
    for q in range(4):
        m=lgb.LGBMRegressor(n_estimators=350,learning_rate=0.05,num_leaves=40,min_child_samples=60,reg_lambda=5,subsample=.7,subsample_freq=1,colsample_bytree=.7,n_jobs=1,verbose=-1,importance_type='gain').fit(X[tr&(fold!=q)],y[tr&(fold!=q)],sample_weight=w[tr&(fold!=q)]); pr[fold==q]=m.predict(X[fold==q]); gain=gain+m.feature_importances_
    yn=dm(y-pr,~bad); out[f'y{k}a']=pa.array(y.astype(np.float32)); out[f'y{k}']=pa.array(yn.astype(np.float32)); print(f'C{k} gain %',sorted([(int(round(100*v/gain.sum())),n) for n,v in zip(F,gain)],reverse=True)[:8])
    for p,q in ((5,10.5),(10.5,12),(12,14),(14,15),(15,16),(16,17),(17,17.5),(17.5,18)): m=~bad&(g>=p)&(g<q); print(f'   G {p}-{q} n {m.sum()} {mad(y[m]):.4f} -> {mad(yn[m]):.4f} photon {np.median(e[m]):.4f}',flush=True)
pq.write_table(pa.table(out),T+'data/cal.parquet',compression='zstd'); print('written',len(sid))
