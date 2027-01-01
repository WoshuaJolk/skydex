"""Replication score: a period found in one season must reappear in another season of the same asteroid."""
import json,sys,numpy as np,itertools,os
sys.path.insert(0,'.'); import blind
sp=json.load(open('./spin.json'))
_c={}
def prep(f,num):
    if f not in _c: _c[f]=blind.prep(f,sp.get(num))[0]
    return _c[f]
def targeted(f,num,P,tol=0.015):
    d=prep(f,num)
    if d is None: return None
    t,r,Ps,sd=d
    if (t.max()-t.min())*24/4 < P*(1-tol)*0.999: return None   # need >=4 orbits
    pk=blind.peaks(t,r,Ps,fixed=(P*(1-tol),P*(1+tol)),top=1)
    return pk[0] if pk else None
def pair_score(fa,fb,num_a,num_b,peaks_a,X=4.0,ntop=5):
    best=None
    for p in peaks_a[:ntop]:
        if p['Sjk']<X: continue
        q=targeted(fb,num_b,p['P'])
        if q is None: continue
        sc=min(p['Sjk'],q['Sjk'])
        if best is None or sc>best['score']: best=dict(score=sc,P=p['P'],SjkA=p['Sjk'],SjkB=q['Sjk'],PB=q['P'])
    return best
