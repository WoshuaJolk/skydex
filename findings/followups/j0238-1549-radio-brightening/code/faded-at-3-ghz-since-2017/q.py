import requests,re,glob,json
from concurrent.futures import ThreadPoolExecutor
P={f[:10]:tuple(map(float,re.search(r'RA ([\d.]+) deg, Dec ([-+\d.]+)',open(f).read()).groups())) for f in sorted(glob.glob('j*.md'))}
def go(n):
    r,d=P[n]; q=f"SELECT Observation.observationID,Plane.productID,Plane.time_bounds_lower,Artifact.uri,Plane.dataRelease FROM caom2.Observation AS Observation JOIN caom2.Plane AS Plane ON Observation.obsID=Plane.obsID JOIN caom2.Artifact AS Artifact ON Plane.planeID=Artifact.planeID WHERE Observation.collection='VLASS' AND INTERSECTS(CIRCLE('ICRS',{r},{d},0.01),Plane.position_bounds)=1"
    for _ in range(2):
        try: return n,requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync',params=dict(LANG='ADQL',FORMAT='csv',QUERY=q),timeout=90).text
        except Exception as e: x=repr(e)
    return n,x
with ThreadPoolExecutor(6) as p: R=dict(p.map(go,P))
json.dump(R,open('v.json','w')); json.dump(P,open('pos.json','w'))
for n,t in R.items(): L=t.strip().split('\n'); print(n,P[n],len(L)-1); [print('  ',l[:230]) for l in L[1:] if 'ql' in l and 'pbcor.tt0.subim.fits' in l and 'rms' not in l]
