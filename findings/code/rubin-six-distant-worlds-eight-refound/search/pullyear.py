# all other nights of the year: small nights whole, big ones in slices
import pandas as pd,os,glob,concurrent.futures as cf; from pully import f; from pull2 import g
os.makedirs('part',exist_ok=True); N=pd.read_pickle('nights.pkl'); N=N[N.n>250]; have={int(x[4:-8]) for x in glob.glob('yr/n*.parquet')}; N=N[~N.night.isin(have)]
big=N[N.n>90000].night.tolist(); small=N[N.n<=90000].night.tolist(); print(len(small),'small',len(big),'big',flush=True)
def one(a): return g(a) if isinstance(a,tuple) else f(a)
J=[(n,k,20) for n in big for k in range(20)]+small
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(one,J):
        if 'FAIL' in str(r) or not isinstance(r[1],(tuple,int)) : print(*r,flush=True)
for n in big:
    P=[pd.read_parquet(x) for x in glob.glob(f'part/n{n}_*.parquet')]
    if len(P)==20: pd.concat([x for x in P if len(x)],ignore_index=True).drop_duplicates('measurement_id').to_parquet(f'yr/n{n}.parquet')
    else: print('incomplete',n,len(P))
print('finished',len(glob.glob('yr/n*.parquet')),flush=True)
