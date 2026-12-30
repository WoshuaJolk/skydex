from tap import q; import concurrent.futures as cf,pandas as pd
def f(r): return q(f"SELECT FLOOR(o.firstmjd-0.5) AS night, COUNT(*) AS n FROM alerce_tap.object AS o WHERE o.sid=1 AND o.n_det=1 AND o.firstmjd>={r[0]}.5 AND o.firstmjd<{r[1]}.5 GROUP BY FLOOR(o.firstmjd-0.5)",100)
E=[60980,61085,61095,61110,61140,61180,61220,61260,61300,61380]
with cf.ThreadPoolExecutor(3) as ex: r=pd.concat([x for x in ex.map(f,zip(E[:-1],E[1:])) if len(x)])
r['night']=r.night.astype(int); r=r.sort_values('night').reset_index(drop=True); r.to_pickle('nights.pkl'); print(len(r),'nights',r.n.sum()); print(' '.join(f'{a}:{b}' for a,b in r.values.astype(int)))
