"""grade.py [--open] : amendment 2. quality cut (night-median conc 0.385-0.60, night mag scatter <=0.30) then S/N cuts per gap class (<=10 d, >10 d) from the mirrored control only"""
import sys; sys.path.insert(0,'src'); import collect,numpy as np,pandas as pd
def good(l):
    d=l['det']; g=d.groupby(np.floor(d.tm-.2).astype(int)); c=g.conc.median(); return collect.colour(l) and c.between(.385,.60).all() and (g.mag.std().fillna(0)<=.30).all()
def gap(l): t=l['det'].tm; return 'short' if t.max()-t.min()<=10 else 'long'
def run():
    A,C,T,nf=collect.load(); R=[l for l in collect.ded(A) if good(l)]; K=[l for l in collect.ded(C) if good(l)]; cut={}
    for g in('short','long'):
        s=sorted([l['minsnr'] for l in K if gap(l)==g],reverse=True); cut[g]=max(5.,np.ceil(s[0]*10)/10+.1) if s else 5.
        print(g,'gap: control links',len(s),'top S/N',[round(x,1) for x in s[:6]],'-> cut %.1f'%cut[g],'| real above cut',sum(gap(l)==g and l['minsnr']>=cut[g] for l in R))
    return A,C,R,K,cut,nf
if __name__=='__main__':
    A,C,R,K,cut,nf=run(); print('fields',nf)
    if '--open' in sys.argv:
        for l in sorted(R,key=lambda l:-l['minsnr']):
            if l['minsnr']<cut[gap(l)]: continue
            d=l['det'].sort_values('tm'); g=d.groupby(np.floor(d.tm-.2).astype(int)); print(l['ps'],gap(l),l['cls'],'S/N %.1f'%l['minsnr'],' ; '.join(f"{k} {''.join(q.band)} ({q.ra.mean():.4f},{q.dec.mean():.4f}) {q.mag.mean():.2f}+-{q.mag.std():.2f} c{q.conc.median():.2f}" for k,q in g))
