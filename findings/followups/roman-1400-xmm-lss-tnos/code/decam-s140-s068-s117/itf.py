import urllib.request,gzip,numpy as np,pickle,sys
from orb import *; from astropy.time import Time
ids=sys.argv[1:]
import os
if not os.path.exists('itf.gz'):
    with urllib.request.urlopen('https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz',timeout=60) as u, open('itf.part','wb') as f:
        while (b:=u.read(1<<20)): f.write(b)
    os.rename('itf.part','itf.gz')
O=objs(ids); G=np.arange(60100.,61404.,1.); E=EARTH(utc2tdb(G)); TR={}
for i in ids: p=pickle.load(open(f'orbit_{i}.pkl','rb'))[0]; w=O[i].sky(p,utc2tdb(G),E)[0]; TR[i]=w
n=0;tot=0
import datetime; j0=datetime.date(1858,11,17).toordinal()
hits=[]
for l in gzip.open('itf.gz','rt',errors='replace'):
    tot+=1
    if l[15:19] not in('2023','2024','2025','2026'): continue
    try: d=datetime.date(int(l[15:19]),int(l[20:22]),int(l[23:25])).toordinal()-j0+float('0'+l[25:32].strip()); ra=15*(int(l[32:34])+int(l[35:37])/60+float(l[38:44])/3600); s=-1 if l[44]=='-' else 1; de=s*(int(l[45:47])+int(l[48:50])/60+float(l[51:56] or 0)/3600)
    except ValueError: continue
    if not(25<ra<45 and -10<de<0): continue
    n+=1; k=d-G[0]; a=int(k)
    if a<0 or a+1>=len(G): continue
    v=np.array([np.cos(np.radians(de))*np.cos(np.radians(ra)),np.cos(np.radians(de))*np.sin(np.radians(ra)),np.sin(np.radians(de))])
    for i in ids:
        w=TR[i][a]*(1-k+a)+TR[i][a+1]*(k-a); sep=np.linalg.norm(w-v)*206265
        if sep<60: hits.append((round(sep,1),i,l.rstrip()))
print('lines',tot,'in area',n); [print(*h) for h in sorted(hits)[:25]]
