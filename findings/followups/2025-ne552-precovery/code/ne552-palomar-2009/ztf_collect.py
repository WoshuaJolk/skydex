from forecast import *
def solution():return s
def track(state,t):return ang(predict(state,t,'I41'))

import concurrent.futures as cf, requests
Path("ztf").mkdir(exist_ok=True)
s=solution()
print(s,flush=True)
def collect(y):
 p=Path('ztf',str(y)+'.csv')
 if p.exists():return
 lo=Time(f'{y}-01-01').jd;hi=Time(f'{y+1}-01-01').jd
 t=np.arange(lo,hi,4.)-2400000.5
 a,b=track(s,t);a=np.degrees(np.unwrap(np.radians(a)))
 params={'POS':f'{np.mean([a.min(),a.max()])%360:.5f},{np.mean([b.min(),b.max()]):.5f}','SIZE':f'{max(np.ptp(a),np.ptp(b))+.20:.4f}','WHERE':f"obsjd >= {lo} AND obsjd < {hi} AND infobits=0 AND filtercode='zr' AND maglimit>19.7 AND seeing<3.0",'RESPONSEFORMAT':'csv'}
 try:
  z=requests.get("https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci",params=params,timeout=64)
  print(y,z.status_code,len(z.content),z.text[:38],flush=True)
  if z.ok and 'filefracday' in z.text[:800]:p.write_bytes(z.content)
 except Exception as e:print(y,str(e)[:80])
with cf.ThreadPoolExecutor(2) as pool:list(pool.map(collect,range(2018,2026)))
