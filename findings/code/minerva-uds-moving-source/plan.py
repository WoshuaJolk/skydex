from pathlib import Path
import numpy as np,pandas as pd
R=Path('.')
def meta():
 q=pd.read_csv(R/'jwfull.csv')
 q=q[q.obs_id.str.startswith('jw07814')].drop_duplicates('obs_id').copy()
 q['mjd']=.5*(q.t_min+q.t_max)
 q['filter']=((q.em_min+q.em_max)*.5e6).round(3)
 q['v']=q.obs_id.str[:13]
 q['det']=q.obs_id.str.split('_').str[-1]
 q['j']=q.obs_id.str[20:25].astype(int)
 q['o']=q.obs_id.str.slice(7,10).astype(int)
 q['seq']=q.obs_id.str.slice(10,13).astype(int)
 q['d']=q.obs_id.str.slice(-2)
 return q[~q.det.str.contains('long')].sort_values('mjd').reset_index(drop=True)
