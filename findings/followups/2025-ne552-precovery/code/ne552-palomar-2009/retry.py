from downps import *
d=pd.read_csv('jobs.csv')
with ThreadPoolExecutor(2)as p:list(p.map(work,d.itertuples(index=False)))
