"""Refit of the raw Gaia star tracking (blind) for the targets"""
import os,csv;csv.field_size_limit(10**9)
import orbit,numpy as np,pandas as pd
from multiprocessing import Pool
T=pd.read_csv('targ.csv',dtype={'source_id':str}).set_index('source_id')
def go(s):
    f=f'zip/{s}.EPOCH_ASTROMETRY.zip'
    if not os.path.exists(f):return None
    d=orbit.reduce_epochs(list(csv.DictReader(open(f))));o=orbit.vet(d,T.period[s],nboot=40);o.pop('lin');return dict(id=s,Pcat=T.period[s],acat=T.semi_major_axis[s],ecat=T.eccentricity[s],**{k:(round(float(v),4)) for k,v in o.items()})
if __name__=='__main__':
    with Pool(5) as p:r=pd.DataFrame([x for x in p.imap(go,[s for s in T.index if s!='4274206214370247936']) if x]);r['P']*=365.25;r.to_csv('vetast.csv',index=False);print(r.T.to_string())
