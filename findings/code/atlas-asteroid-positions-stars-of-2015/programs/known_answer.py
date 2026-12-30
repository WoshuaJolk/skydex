"""Known answer for judge_pics.py: invented pictures, true slope 1 or 0 for ATLAS and for Mt. Lemmon, 15 mas of scatter for a picture, an own shift for each telescope"""
import numpy as np
from judge_pics import *
g=np.random.default_rng(1); M=np.genfromtxt('pm8.csv',delimiter=',',skip_header=1)[:,1:3]
def make(k0,kl,noise):
    out=[]
    for s,n,o in(('atlas_haleakela',8,8),('atlas_mauna_loa',8,8),('atlas_rio_hurtado',8,0),('atlas_sutherland',8,0),('catalina_lemmon',14,0)):
        c=g.normal(0,20,2)
        for i in range(n+o):
            y=g.uniform(2024,2026.8) if i<n else g.uniform(2018.9,2020); m=M[g.integers(768)]; k=kl if s[0]=='c' else k0; v=c-k*m*(y-2015.5)+g.normal(0,noise,2); out.append(dict(year=y,east=v[0],north=v[1],pm_east=m[0],pm_north=m[1],source=s))
    return out
for k0,kl,z in((1,0,15),(0,0,15),(1,1,15),(1,0,40)):
    a=[];b=[];c=[]
    for _ in range(30): R=make(k0,kl,z); A=[x for x in R if x['source'][0]=='a']; a.append(fit([x for x in A if x['year']>=2024])[0]); b.append(fit(A,None,True)[0]); c.append(fit([x for x in R if x['source'][0]=='c'])[0])
    print('truth: ATLAS',k0,'Mt. Lemmon',kl,'scatter',z,'| ATLAS slope %.2f +- %.2f | year off by %.2f +- %.2f | Mt. Lemmon %.2f +- %.2f'%(np.mean(a),np.std(a),np.mean(b),np.std(b),np.mean(c),np.std(c)))
