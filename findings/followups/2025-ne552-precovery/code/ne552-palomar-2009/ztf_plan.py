from forecast import *
def solution():return s
def track(state,t):return ang(predict(state,t,'I41'))

import concurrent.futures as cf
from ztf_fetch import fetch
s=solution()
allframes=[]
def URL(r):
 f=str(r.filefracday)
 return f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06}_{r.filtercode}_c{int(r.ccdid):02}_o_q{int(r.qid)}_'
for f in sorted(Path('ztf').glob('20??.csv')):
 d=pd.read_csv(f)
 q=d[(d.filtercode=='zr')&(d.seeing<3)&(d.maglimit>19.7)&(d.infobits==0)].copy()
 if not len(q):continue
 t=q.obsjd-2400000.5+q.exptime/172800
 x,y=track(s,t.to_numpy())
 dra=((x-q.crval1+180)%360-180)*np.cos(np.deg2rad(q.crval2));dde=(y-q.crval2)
 det=q.cd11*q.cd22-q.cd12*q.cd21
 q['px']=q.crpix1+(dra*q.cd22-dde*q.cd12)/det
 q['py']=q.crpix2+(-dra*q.cd21+dde*q.cd11)/det
 q['date']=q.obsdate.str[:10];q['pta']=x;q['ptd']=y;q['mjd']=t
 q=q.query('px>62 and px<3010 and py>62 and py<3018').sort_values(['maglimit','filefracday'],ascending=[False,True]).drop_duplicates('date')
 print(f,len(d),len(q),flush=True)
 allframes.append(q)
q=pd.concat(allframes).sort_values('date')
q['url']=[URL(r) for r in q.itertuples()]
q=q[['filefracday','date','mjd','expid','field','ccdid','qid','seeing','maglimit','exptime','pta','ptd','url']]
q.to_csv('nights.csv',index=False)
with cf.ThreadPoolExecutor(2) as pool:list(pool.map(lambda r:fetch(r,'diff','ek'),q.itertuples()))
