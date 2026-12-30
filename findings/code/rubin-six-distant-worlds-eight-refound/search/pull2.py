# as pully.py, but each night cut into time slices so big nights fit in one query
import sys,time,os,pandas as pd; from tap import q; from pully import S1,S2
import concurrent.futures as cf
def g(a):
    n,k,K=a; fn=f'part/n{n}_{k}.parquet'
    if os.path.exists(fn): return n,k,'cached'
    lo=n+.5+k/K; hi=n+.5+(k+1)/K; t=time.time(); e_=''
    for _ in range(3):
        try:
            r=[]
            for S in (S1,S2):
                try: r.append(q(S%(lo,hi),110))
                except pd.errors.EmptyDataError: pass
            r=[x for x in r if len(x)]
            d=pd.concat(r).drop_duplicates('measurement_id') if r else pd.DataFrame(); d.to_parquet(fn); return n,k,len(d),round(time.time()-t,1)
        except Exception as e: e_=str(e)[:200]; time.sleep(2)
    return n,k,'FAIL',e_
if __name__=='__main__':
    os.makedirs('part',exist_ok=True); K=20
    J=[(n,k,K) for n in map(int,sys.argv[1].split(',')) for k in range(K)]
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(g,J):
            if r[2]=='FAIL' or (r[2]!='cached' and r[2]>0): print(*r,flush=True)
