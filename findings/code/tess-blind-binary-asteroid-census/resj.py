import os
"""v2: recompute top-5 peak Sjk with centred windows (stored P, window width; centre = left edge + width/2)."""
import sys,json,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rep, esearch as E
def one(line):
    r=json.loads(line)
    if not r.get('testable') or not r.get('peaks'): return json.dumps(r)
    try:
        d=rep.prep(r['file'],r['num'])
        if d is None: r['v2_err']='prep'; return json.dumps(r)
        t,rr,Ps,_=d; sd=E.robust_sd(rr); rf=E.red_factor(rr)
        for p in r['peaks']:
            f,w=p['phase']; c=(f+w/2)%1; p['phase_v1']=p['phase']; p['phase']=[c,w]; p['Sjk_v1']=p['Sjk']
            p['Sjk']=float(E.jackknife(t,rr,p['P'],(c,w),sd,rf))
    except Exception as e: r['v2_err']=str(e)
    return json.dumps(r)
if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]
    L=open(src).read().splitlines()
    with ProcessPoolExecutor(4) as ex, open(dst,'w') as o:
        for i,s in enumerate(ex.map(one,L,chunksize=8)):
            o.write(s+'\n')
            if i%500==0: print(i,flush=True)
