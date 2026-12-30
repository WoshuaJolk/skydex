# TIC numbers (VizieR IV/39) and QLP files (MAST) for Gaia transit stars without a known signal, G < 14, and for the star of the entry
import json,requests,os
from match import *
from concurrent.futures import ThreadPoolExecutor
import random; K1=[o for o in O if o[-1] and o[9]<14]; random.Random(3).shuffle(K1); ids={o[0] for o in K1[:80]}; S=[g for g in G if g['source_id'] in ids]; Q=requests.Session(); Q.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=20))
def go(g):
    a,d=float(g['ra']),float(g['dec']); L=[]
    for _ in range(3):
        try:
            t=Q.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=IV/39/tic82&-c=%.6f%s%.6f&-c.rs=5&-out=TIC,Tmag,Rad,Mass,Teff,_r&-out.max=20'%(a,'%2b' if d>=0 else '-',abs(d)),timeout=25).text; L=[[y.strip() for y in l.split('\t')] for l in t.split('\n') if l and l[0]!='#'][3:]; break
        except Exception: pass
    L=[l for l in L if len(l)>=6 and l[1]]
    if not L: return None
    t=min(L,key=lambda l:abs(float(l[1])-float(g['phot_g_mean_mag'])+.5)); r={'service':'Mast.Caom.Filtered','format':'json','pagesize':500,'params':{'columns':'obs_id,provenance_name,sequence_number,dataURL','filters':[{'paramName':'target_name','values':[t[0]]},{'paramName':'provenance_name','values':['QLP']}]}}; f=None
    for _ in range(3):
        try: f=Q.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(r)},timeout=40).json()['data']; break
        except Exception: pass
    if f is None: return None
    return dict(g=g,tic=t[0],tmag=float(t[1]),rad=t[2],mass=t[3],teff=t[4],files=sorted({x['dataURL'] for x in f if x['dataURL']}))
with ThreadPoolExecutor(16) as p: R=list(p.map(go,S))
print(len(S),'stars; not resolved',sum(r is None for r in R)); R=[r for r in R if r]; json.dump(R,open('ticK.json','w')); print('with files',sum(bool(r['files']) for r in R),'files',sum(len(r['files']) for r in R))
