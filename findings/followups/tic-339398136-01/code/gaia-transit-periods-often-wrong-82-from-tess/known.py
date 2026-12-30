# are the passing stars already known elsewhere? VSX within 5 arcsec, and any mention on Skydex
import json,requests
from concurrent.futures import ThreadPoolExecutor
a=[x for x in json.load(open('judged.json')) if x['good']]; T={r['g']['source_id']:r['g'] for r in json.load(open('tic.json'))}; L=open('llms.txt').read(); S=requests.Session()
def go(x):
    g=T[x['id']]; d=float(g['dec']); v=''
    for _ in range(3):
        try:
            t=S.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B/vsx/vsx&-c=%.6f%s%.6f&-c.rs=5&-out=Name,Type,Period&-out.max=3'%(float(g['ra']),'%2b' if d>=0 else '-',abs(d)),timeout=25).text; r=[l for l in t.split('\n') if l and l[0]!='#'][3:]; v=' '.join(y.strip() for y in r[0].split('\t')) if r else ''; break
        except Exception: v='?'
    return x['id'],dict(tic=x['tic'],P=x['P'],vsx=v,sky=(x['tic'] in L) or (x['id'] in L))
with ThreadPoolExecutor(10) as p: K=dict(p.map(go,a))
json.dump(K,open('known.json','w')); print('vsx',sum(bool(k['vsx']) for k in K.values()),'skydex index',sum(k['sky'] for k in K.values()))
for k in K.values():
    if k['vsx'] or k['sky']: print(k['tic'],round(k['P'],5),'|',k['vsx'],'|',k['sky'])
