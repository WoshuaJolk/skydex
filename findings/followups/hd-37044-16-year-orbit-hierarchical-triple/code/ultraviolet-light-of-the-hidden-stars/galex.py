"""GALEX near-ultraviolet magnitudes for a list of Gaia stars, from the MAST position match (nearest within 4 arcsec, all-sky survey only).
usage: galex.py list.csv  ->  list_nuv.csv"""
import csv,sys,json,requests
from concurrent.futures import ThreadPoolExecutor
U='https://mast.stsci.edu/api/v0/invoke'
def chunk(a):
    k0,rows=a
    # Gaia position moved to 2006, the middle of the GALEX survey
    D=[dict(k=float(i),ra=float(r['ra'])-10*float(r['pmra'])/3.6e6,dec=float(r['dec'])-10*float(r['pmdec'])/3.6e6) for i,r in enumerate(rows)]
    q=dict(service='Mast.Galex.Crossmatch',data=dict(fields=[dict(name=n,type='float') for n in('k','ra','dec')],data=D),
           params=dict(raColumn='ra',decColumn='dec',radius=4/3600),format='json',pagesize=5000,page=1,timeout=40)
    for t in range(3):
        try:
            j=requests.post(U,data={'request':json.dumps(q)},timeout=45).json()
            if j['status']=='COMPLETE':break
        except Exception as e:j=None
    else:print('chunk failed',k0);return []
    o={}
    for d in j['data']:
        i=int(d['k'])
        if d['survey']=='AIS' and d['nuv_mag']>0 and(i not in o or d['dstArcSec']<o[i]['dstArcSec']):o[i]=d
    return [{**r,**{n:o[i][n] for n in('dstArcSec','nuv_mag','nuv_magerr','fuv_mag','nuv_artifact','fov_radius','e_bv')}} for i,r in enumerate(rows) if i in o]
f=sys.argv[1][:-4];R=list(csv.DictReader(open(f+'.csv')))
with ThreadPoolExecutor(4) as p:X=[y for c in p.map(chunk,[(i,R[i:i+100]) for i in range(0,len(R),100)]) for y in c]
print(f,len(R),'matched',len(X))
w=csv.DictWriter(open(f+'_nuv.csv','w'),X[0].keys());w.writeheader();w.writerows(X)
