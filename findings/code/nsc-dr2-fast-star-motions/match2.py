"""Amendment 6 (post hoc). New slow controls for every unblended fast star, matched in colour. Pool: all Gaia stars under 0.02 arcsec/yr in the cached field lists that are eligible by exposures and were never used before.
Match: BP-RP within 0.3, G within 0.4, expected detections within a factor 1.5, time span within a factor 1.25. Among those the nearest on the sky, each control used once; stars served in hash order. No NSC detection is looked at. Writes cache pool3.json."""
import csv,json,glob,os,math,collections,numpy as np; import candidates as K; from common import *; from eligible2 import Elig,PMIN
def info(e,s): I,w=e.exp(s); t=e.t[I][w>PMIN]; return float(w.sum()),float(np.ptp(t)) if len(t) else 0.
if __name__=='__main__':
    e=Elig(); S=[r for r in csv.DictReader(open('sample2.csv')) if r['stratum']=='main' and r['role']=='program' and int(r['bin'])>=3 and r['blend']!='1']; ST={o['source_id']:o['star'] for o in json.load(open(C+'pool2.json'))}; no=set(ST)|K.earlier_test()[0]; P={}   # K: module not attached; stars already used in an earlier test of ours
    for f in glob.glob(C+'field/*.json'):
        for r in json.load(open(f)):
            if r['source_id'] in no or r['source_id'] in P: continue
            s=K.star(r)
            if s['pm']<20 and np.isfinite(s['bp_rp']) and K.good(s) and not K.inreg(s): P[r['source_id']]=s
    L=list(P.values()); c0=np.array([s['bp_rp'] for s in L]); g0=np.array([s['phot_g_mean_mag'] for s in L]); u=np.array([e.v(math.radians(s['ra']),math.radians(s['dec'])) for s in L]); free=np.ones(len(L),bool); memo={}; out=[]; sep=[]; miss=collections.Counter(); got=collections.Counter()
    S.sort(key=lambda r:K.h('m'+r['source_id']))
    for r in S:
        s=ST[r['source_id']]; n,T=info(e,s); d=u@e.v(math.radians(s['ra']),math.radians(s['dec'])); J=np.where(free&(np.abs(c0-s['bp_rp'])<=.3)&(np.abs(g0-s['phot_g_mean_mag'])<=.4))[0]; J=J[np.argsort(-d[J])]
        for j in J[:300]:
            if j not in memo: memo[j]=(e.ok(L[j])[0],)+info(e,L[j])
            ok,m,t=memo[j]
            if ok and 1/1.5<=m/n<=1.5 and 1/1.25<=t/T<=1.25: free[j]=False; out.append(dict(source_id=L[j]['source_id'],role='control',parent=r['source_id'],stratum='main',bin=0,nexp=round(m,1),star=L[j])); sep.append(math.degrees(math.acos(min(1,d[j])))); got[r['bin']]+=1; break
        else: miss[r['bin']]+=1
    A=[(ST[o['parent']],o['star']) for o in out]; md=lambda k:np.median([b[k]-a[k] for a,b in A]); print('pool',len(L),'pairs',len(out),'per bin',dict(sorted(got.items(),key=lambda x:int(x[0]))),'unmatched',dict(miss)); print('separation deg, percentiles 25 50 75 90',np.percentile(sep,[25,50,75,90]).round(2),'same field',sum(x<.2 for x in sep),'| median difference BP-RP %.3f G %.3f'%(md('bp_rp'),md('phot_g_mean_mag')))
    json.dump(out,open(C+'pool3.json','w'))
