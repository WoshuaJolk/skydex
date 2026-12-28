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
            x=requests.get(n[k]+'?center=92.5951059,-60.6686551&size=0.05deg',timeout=30)
            if x.content[:6]==b'SIMPLE':open(f,'wb').write(x.content);return 1
        except Exception:pass
        time.sleep(1)
    return 0
import random;random.seed(1);k=[x for x in n if x[-1] in '456'];o=[x for x in n if x[-1] in '123'];random.shuffle(o);random.shuffle(k);n0=k[:420]+o[:180]
print(len(n),len(k),len(o),flush=True);print(sum(T(4).map(g,n0)),flush=True)
