import sys,time,os,pandas as pd; from tap import q
import concurrent.futures as cf
CO="d.measurement_id,d.visit,d.detector,d.snr,d.psfflux,d.trailflux,d.traillength,d.trailangle,d.reliability,d.isdipole,d.isnegative,d.pixelflags_streakcenter,d.pixelflags_edge,d.glint_trail"
S1=f"SELECT o.oid,o.firstmjd AS mjd,o.meanra AS ra,o.meandec AS dec,{CO} FROM alerce_tap.object AS o JOIN alerce_tap.lsst_detection AS d ON o.oid=d.oid WHERE o.sid=1 AND d.sid=1 AND o.n_det=1 AND o.firstmjd>=%s AND o.firstmjd<%s"
S2=f"SELECT d.oid,e.mjd,e.ra,e.dec,{CO} FROM alerce_tap.object AS o JOIN alerce_tap.lsst_detection AS d ON o.oid=d.oid JOIN alerce_tap.detection AS e ON e.oid=d.oid AND e.measurement_id=d.measurement_id WHERE o.sid=1 AND d.sid=1 AND e.sid=1 AND o.n_det>=2 AND o.n_det<=40 AND o.firstmjd>=%s AND o.firstmjd<%s AND o.lastmjd-o.firstmjd<0.2"
def f(n):
    fn=f'yr/n{n}.parquet'
    if os.path.exists(fn): return n,'cached',0
    t=time.time(); last=''
    for k in range(2):
        try:
            a=q(S1%(n+.5,n+1.5),110); b=q(S2%(n+.5,n+1.5),110); r=pd.concat([x for x in (a,b) if len(x)]).drop_duplicates('measurement_id'); r.to_parquet(fn); return n,(len(a),len(b)),round(time.time()-t,1)
        except Exception as e: last=str(e)[:160]; time.sleep(2)
    return n,last,round(time.time()-t,1)
if __name__=='__main__':
    N=pd.read_pickle('nights.pkl').night.astype(int).tolist(); N=[n for n in N if n<61381]; N=sorted(N,key=lambda n:(n<61217 or n>61234,n),reverse=True)
    with cf.ThreadPoolExecutor(3) as ex:
        for r in ex.map(f,N): print(*r,flush=True)
