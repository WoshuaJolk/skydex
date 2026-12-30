from mpcb import *; import pickle,concurrent.futures as cf
f=pd.read_pickle('fast.pkl'); B=[f.iloc[k:k+12] for k in range(0,len(f),12)]; R={}
def g(s):
    for k in range(3):
        try:
            o=parse(batch(s)); 
            if all(i in o for i in s.index): return o
        except Exception as e: print(str(e)[:80],flush=True)
        time.sleep(3)
    return {}
with cf.ThreadPoolExecutor(2) as ex:
    for o in ex.map(g,B): R.update(o); pickle.dump(R,open('mpc.pkl','wb')); print(len(R),flush=True)
