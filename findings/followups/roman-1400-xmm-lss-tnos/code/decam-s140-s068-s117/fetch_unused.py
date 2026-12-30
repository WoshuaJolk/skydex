import csv,sys,time,os,psutil
from concurrent.futures import ProcessPoolExecutor as PP, as_completed
psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
def job(r):
    os.environ['OMP_NUM_THREADS']='1'
    from meas import run
    t=time.time()
    try: return r,run(r,30,'hold')[1],time.time()-t
    except Exception as e: return r,'FAIL '+repr(e)[:160],time.time()-t
if __name__=='__main__':
    R=[r for r in csv.DictReader(open(sys.argv[1])) if r['obj'] in sys.argv[2].split(',') and r['band'] in sys.argv[3].split(',')]
    R.sort(key=lambda r:(sys.argv[2].split(',').index(r['obj']),r['band']=='g',-float(r['frac'])))
    print(len(R),flush=True)
    with PP(3) as ex:
        for f in as_completed([ex.submit(job,r) for r in R]):
            r,m,t=f.result(); print('H',r['obj'],r['caldat'],r['band'],r['hdu'],m,round(t),'s',flush=True)
