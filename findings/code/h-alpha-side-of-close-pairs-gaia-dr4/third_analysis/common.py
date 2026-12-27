import duckdb,numpy as np
IDS=[5864320033538103808,511918290185716992,5854521048469582208,465170418726583296,5598105079935066496,2011769175438001792,464601391399372800,2067867362498337152,5978698590355238912]
def load(s,b='rp',d='raw',scan='raw/scan.csv'):
    c=duckdb.connect(); c.execute("SET threads=1")
    q=c.execute(f"select transit_id,{b}_obs_time,{b}_pseudo_wavelength,{b}_flux,{b}_flux_error,{b}_gate,{b}_masked_samples,window_class,{b}_ccd_proc_flags,{b}_ac_rate,{b}_ac_window_centre,{b}_ac_ce,fov,row,theta from '{d}/xp_{s}.parquet' join read_csv('{scan}') using(transit_id) where {b}_obs_time is not null order by 2").fetchall()
    o={'tid':np.array([r[0] for r in q]),'t':np.array([r[1] for r in q])}
    n=len(q); X=np.full((n,60),np.nan); F=X.copy(); E=X.copy(); m=np.zeros(n,int)
    for i,r in enumerate(q):
        x,f,e=[np.array([np.nan if v is None else v for v in r[k]],float) for k in (2,3,4)]
        if len(x)!=60: continue
        k=np.argsort(x); X[i],F[i],E[i]=x[k],f[k],e[k]; m[i]=len(r[6] or [])
    o.update(X=X,F=F,E=E,nmask=m,gate=np.array([-1 if r[5] is None else r[5] for r in q]),wc=np.array([r[7] for r in q]),flag=np.array([r[8] or 0 for r in q]),acr=np.array([np.nan if r[9] is None else r[9] for r in q],float),acw=np.array([np.nan if r[10] is None else r[10] for r in q],float),acc=np.array([np.nan if r[11] is None else r[11] for r in q],float),fov=np.array([r[12] for r in q]),row=np.array([r[13] for r in q]),th=np.array([r[14] for r in q],float))
    return o
def loadc(s,f,scan='raw/scan_ctrl.csv',b='rp'):
    c=duckdb.connect(); c.execute("SET threads=1")
    c.execute(f"create temp table q as select t.*,g.fov,g.row,g.theta from (select * from '{f}' where source_id={s} and rp_obs_time is not null) t join read_csv('{scan}') g using(source_id,transit_id)")
    q=c.execute("select transit_id,rp_obs_time,rp_pseudo_wavelength,rp_flux,rp_flux_error,rp_gate,rp_masked_samples,window_class,rp_ccd_proc_flags,rp_ac_rate,rp_ac_window_centre,rp_ac_ce,fov,row,theta from q order by 2").fetchall()
    n=len(q); X=np.full((n,60),np.nan); F=X.copy(); E=X.copy()
    for i,r in enumerate(q):
        if r[2] is None or r[3] is None: continue
        x,h,e=[np.array([np.nan if v is None else v for v in r[k]],float) for k in (2,3,4)]
        if len(x)==60: k=np.argsort(x); X[i],F[i],E[i]=x[k],h[k],e[k]
    return dict(tid=np.array([r[0] for r in q]),t=np.array([r[1] for r in q]),X=X,F=F,E=E,gate=np.array([-1 if r[5] is None else r[5] for r in q]),wc=np.array([r[7] for r in q]),flag=np.array([r[8] or 0 for r in q]),fov=np.array([r[12] for r in q]),row=np.array([r[13] for r in q]),th=np.array([r[14] for r in q],float))
