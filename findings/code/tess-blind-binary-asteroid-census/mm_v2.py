import os
import json,sys,random,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep
R=[json.loads(l) for l in open('census/b_cal_v2.jsonl')]
R=[r for r in R if r['testable'] and r['peaks']]
ctl=[r for r in R if '/s3d/' in r['file'] or '/s3s/' in r['file']]
random.seed(1); mm=[]
for _ in range(1500):
    a,b=random.sample(ctl,2)
    if a['num']==b['num']: continue
    s=rep.pair_score(a['file'],b['file'],a['num'],b['num'],a['peaks'],X=0.0)
    mm.append(s['score'] if s else 0)
json.dump(mm,open('census/mm_v2.json','w'))
mm=np.array(mm); print({x:int((mm>=x).sum()) for x in np.arange(5,10.5,0.5)})
