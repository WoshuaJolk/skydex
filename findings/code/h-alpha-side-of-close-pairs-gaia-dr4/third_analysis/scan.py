"""Scan angle of each transit. transit_id -> on-board time (204.8 us units above bit 17), field of view (bits 15-16), CCD row (bits 12-14).
Angle = linear interpolation of the DR4 commanded scan law (scan position angle, north through east) at that time and field of view.
Check: pointing of that field of view must lie within ~0.5 deg of the star."""
import duckdb,numpy as np,glob,sys
c=duckdb.connect(); c.execute("SET threads=1; SET memory_limit='1500MB'")
SL='csl_dr4.parquet'
A={r[0]:r[1:3] for r in c.execute("select source_id,ra,dec from read_csv('raw/astrom.csv')").fetchall()}
if len(sys.argv)>1: A.update({r[0]:r[1:3] for r in c.execute("select source_id,ra,dec from read_csv('raw/field_*.csv',union_by_name=true)").fetchall()})
ob=c.execute(f"select obmt_time from '{SL}' order by obmt_time").fetchnumpy()['obmt_time'].astype(np.int64)
want={}
for f in sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else 'raw/xp_*.parquet')):
    for s,t,o in c.execute(f"select source_id,transit_id,rp_obs_time from '{f}'").fetchall(): want[(t,s)]=(s,o)
KEYS=sorted(want); T=np.array([k[0] for k in KEYS]); obmt=(T>>17)*204800; fov=((T>>15)&3)+1; row=((T>>12)&7)
print('fov',np.unique(fov,return_counts=True),'row',np.unique(row,return_counts=True))
i=np.searchsorted(ob,obmt); lo=np.clip(i-1,0,len(ob)-1); hi=np.clip(i,0,len(ob)-1)
need=np.unique(np.r_[ob[lo],ob[hi]]); c.register('need',{'o':need}) if False else None
import tempfile
c.execute("create table need(o bigint)"); c.executemany("insert into need values (?)",[(int(x),) for x in need])
R=c.execute(f"select obmt_time,bjd_fov1,bjd_fov2,ra_fov1,dec_fov1,scan_angle_fov1,ra_fov2,dec_fov2,scan_angle_fov2 from '{SL}' semi join need on obmt_time=o order by 1").fetchnumpy()
k=R['obmt_time'].astype(np.int64); a=np.searchsorted(k,ob[lo]); b=np.searchsorted(k,ob[hi])
gap=(k[b]-k[a])/1e9; w=np.where(k[b]>k[a],(obmt-k[a])/np.maximum(k[b]-k[a],1),0)
out=[]
for j in range(len(T)):
    s,o=want[KEYS[j]]; f=fov[j]; ra,de=A.get(s,(np.nan,np.nan)); r=np.radians
    def v(q,l): return np.array([np.cos(r(R['dec_fov%d'%f][q]))*np.cos(r(R['ra_fov%d'%f][q])),np.cos(r(R['dec_fov%d'%f][q]))*np.sin(r(R['ra_fov%d'%f][q])),np.sin(r(R['dec_fov%d'%f][q]))])
    p=(1-w[j])*v(a[j],0)+w[j]*v(b[j],0); p/=np.linalg.norm(p); st=np.array([np.cos(r(de))*np.cos(r(ra)),np.cos(r(de))*np.sin(r(ra)),np.sin(r(de))])
    sep=np.degrees(np.arccos(min(1,p@st))); x=np.exp(1j*r(R['scan_angle_fov%d'%f][[a[j],b[j]]])); th=np.degrees(np.angle((1-w[j])*x[0]+w[j]*x[1]))%360
    bj=(1-w[j])*R['bjd_fov%d'%f][a[j]]+w[j]*R['bjd_fov%d'%f][b[j]]
    out.append((s,int(T[j]),int(f),int(row[j]),th,sep,gap[j],(bj-(o if o is not None else np.nan))*86400))
import csv; o=sys.argv[2] if len(sys.argv)>2 else 'raw/scan.csv'
csv.writer(open(o,'w')).writerows([('source_id','transit_id','fov','row','theta','sep_deg','gap_s','dt_s')]+out)
q=np.array([x[4:] for x in out]); print(len(q),'sep pct',np.percentile(q[:,1],[0,50,90,99,100]),'gap',np.percentile(q[:,2],[50,99,100]),'dt',np.nanpercentile(q[:,3],[0,1,50,99,100]))
