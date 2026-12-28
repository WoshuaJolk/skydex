"""SPHEREx cutouts (about 1.5 arcmin) around the star, all exposures"""
import csv,os,requests,time
from concurrent.futures import ThreadPoolExecutor as T
U=[]
for c in('spherex_dr1','spherex_qr3'):
    for r in csv.DictReader(open(c+'.csv')):
        if r['dataproduct_type']=='image' and r['obs_intent']=='science':U.append(r['access_url'])
os.makedirs('sp',exist_ok=True);n={}
for u in U:n.setdefault('_'.join(u.split('/')[-1].split('_')[1:5]),u)
def g(k):
    f='sp/'+k+'.fits'
    if os.path.exists(f):return 1
    for a in range(3):
        try:
            x=requests.get(n[k]+'?center=263.59529,-36.71401&size=0.05deg',timeout=30)
            if x.content[:6]==b'SIMPLE':open(f,'wb').write(x.content);return 1
        except Exception:pass
        time.sleep(1)
    return 0
print(len(n),sum(T(3).map(g,n)))
