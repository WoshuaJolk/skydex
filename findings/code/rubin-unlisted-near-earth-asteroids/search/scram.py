import numpy as np,pandas as pd,sys,multiprocessing as mp,time
from linkall import loadn,fields; from link import link
def job(a):
    n,seed,vis,ra=a; d=loadn(n); d=d[d.visit.isin(vis)].reset_index(drop=True); tm=d.groupby('visit').mjd.median()
    if seed>=0:
        rng=np.random.default_rng(seed); perm=pd.Series(rng.permutation(tm.values),index=tm.index); d['mjd']=d.visit.map(perm)+(d.mjd-d.visit.map(tm)); d=d.sort_values('mjd').reset_index(drop=True)
    L=link(d,minhit=5,vmax=12. if len(d)<60000 else 5.); f=[l for l in L if l['rate']>.45 and l['span']>4]
    return n,ra,seed,len(d),len(L),[(l['n'],round(l['rate'],2),round(l['span'])) for l in f]
if __name__=='__main__':
    mp.set_start_method('fork'); J=[]
    for n in (61093,61094,61095,61096,61381,61388,61392,61395):
        d=loadn(n)
        for vis,ra,dec in fields(d):
            if len(vis)>=50:
                for s in (1,2): J.append((n,s,vis,round(ra)))
    with mp.Pool(6) as p:
        for r in p.imap(job,J): print(f"{r[0]} RA {r[1]} seed {r[2]} dets {r[3]} | all tracks {r[4]} | fast {len(r[5])}, with 9+ dots: {sum(x[0]>=9 for x in r[5])}, most dots {max([x[0] for x in r[5]],default=0)}",flush=True)
