import os
import json,sys,numpy as np,collections,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep
R=[json.loads(l) for l in open('census/b_cal_v2.jsonl')]
R=[r for r in R if r['testable'] and r['peaks']]
def season_pairs(rs):
    by=collections.defaultdict(list)
    for r in rs: by[r['num']].append(r)
    out=[]
    for n,v in by.items():
        for a in v:
            for b in v:
                if abs(a['sector']-b['sector'])>=10: out.append((a,b))
    return out
res={}
for grp in ('s3d','s3s','s3k','s3g'):
    rs=[r for r in R if f'/{grp}/' in r['file']]
    pr=season_pairs(rs); sc=[]
    for a,b in pr:
        s=rep.pair_score(a['file'],b['file'],a['num'],b['num'],a['peaks'],X=0.0)
        sc.append((a['num'],a['sector'],b['sector'],s))
    res[grp]=sc
    v=np.array([x[3]['score'] if x[3] else 0 for x in sc])
    print(grp,'pairs',len(sc),'score>=3',(v>=3).sum(),'>=4',(v>=4).sum(),'>=5',(v>=5).sum(),'>=5.5',(v>=5.5).sum(),'>=6',(v>=6).sum(),'>=7',(v>=7).sum(),'max',v.max(),flush=True)
    for x in sorted(sc,key=lambda x:-(x[3]['score'] if x[3] else 0))[:6]: print('  ',x)
# mismatched null from controls: A from one control asteroid, B from another
ctl=[r for r in R if '/s3d/' in r['file'] or '/s3s/' in r['file']]
random.seed(1); mm=[]
for _ in range(1500):
    a,b=random.sample(ctl,2)
    if a['num']==b['num']: continue
    s=rep.pair_score(a['file'],b['file'],a['num'],b['num'],a['peaks'],X=0.0)
    mm.append(s['score'] if s else 0)
mm=np.array(mm); print('mismatched',len(mm),'>=3',(mm>=3).sum(),'>=4',(mm>=4).sum(),'>=5',(mm>=5).sum(),'>=6',(mm>=6).sum(),'>=7',(mm>=7).sum(),'max',mm.max())
json.dump({k:[[a,b,c,d] for a,b,c,d in v] for k,v in res.items()},open('census/cal_rep_v2.json','w'))
