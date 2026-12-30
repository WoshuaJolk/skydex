# do other stars almost as bright show a false bend in Gaia?
import csv,os,numpy as np,orbit as O
from concurrent.futures import ThreadPoolExecutor
R=[r for r in csv.DictReader(open('near.csv')) if r['source_id']!='6601089375009046528']; R.sort(key=lambda r:float(r['phot_g_mean_mag'])); R=R[:20]
def get(r):
    s=r['source_id']; f=f'brt/{s}.csv'
    if not os.path.exists(f): return s,None
    try: d=O.reduce_epochs(list(csv.DictReader(open(f)))); w=1/np.hypot(d['s'],.13)
    except Exception as e: return s,None
    if d is None: return s,None
    c=[O.lsq(O.base(d,o),d['y'],w) for o in(1,2)]; return s,(len(d['y']),c[0][1],c[1][1],2*np.hypot(*c[1][0][5:7]),float(r['phot_g_mean_mag']))
with ThreadPoolExecutor(6) as t: o=[(s,x) for s,x in t.map(get,R) if x]
print('star visits chi2_straight chi2_bent bend(mas/yr2) G')
for s,x in o: print(s,x[0],*['%.1f'%v for v in x[1:3]],*['%.2f'%v for v in x[3:]])
b=np.array([x[3] for _,x in o]); print(len(o),'stars, bend median %.3f, sorted largest'%np.median(b),np.sort(b)[::-1][:6].round(3),'; this star 0.955')
