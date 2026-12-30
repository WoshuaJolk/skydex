"""periods.py : which periods fit both dips? For n = 1 to 60 the period is (time of the HATPI dip - time of the TESS dip) / n. Every further dip predicted inside TESS light is compared with the light 3 to 10 hours before and after it.
Light: simple summed brightness (not NASA's cleaned light, whose cleaning can weaken dips) of sectors 13, 27 and 104 and, as a second version, of the QLP pipeline for sectors 13 and 27, averaged over 20 minutes. Needs numpy only."""
import os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); T1, T2 = 2054.313, 3105.760; S = {}      # BJD_TDB - 2457000
for k in ((13, 'nasa'), (27, 'nasa'), (104, 'nasa'), (13, 'qlp'), (27, 'qlp')): S[k] = np.loadtxt(os.path.join(HERE, 'tess_s%03d_%s.csv' % k), delimiter=',', skiprows=1).T
def dip(t,y,c):
    h=t-c; i=np.abs(h)<.062; l=(h>-.42)&(h<-.135); r=(h>.135)&(h<.42)
    if i.sum()<5 or max(l.sum(),r.sum())<10: return None
    o=l|r; a=np.polyfit(h[o],y[o],1 if min(l.sum(),r.sum())>=8 else 0); return 1e3*(np.polyval(a,h[i].mean())-y[i].mean())
E={}
for k,(t,y) in S.items(): v=np.array([d for c in np.arange(t[0],t[-1],.05) if abs(c-T1)>.6 for d in [dip(t,y,c)] if d is not None]); E[k]=1.4826*np.median(np.abs(v-np.median(v))); print(k,'known dip:',dip(t,y,T1) and round(dip(t,y,T1),1),'permille; scatter elsewhere %.2f; deepest elsewhere %.1f; span %.1f-%.1f'%(E[k],v.max(),t[0],t[-1]))
good=[]; why={}
for n in range(1,61):
    P=(T2-T1)/n; bad=None; cov=0
    for k,(t,y) in S.items():
        for m in range(int(np.floor((t[0]-T1)/P)),int(np.ceil((t[-1]-T1)/P))+1):
            if m in (0,n): continue
            w=max(.02,abs(m/n)*.04); D=[d for x in np.linspace(-w,w,5) for d in [dip(t,y,T1+m*P+x)] if d is not None]
            if len(D)>=3:
                cov+=1
                if max(D)+3*E[k]<7: bad=(k[0],round(T1+m*P,2),round(max(D),1))
    if bad: why[n]=bad
    else: good.append(round(P,3))
print(len(good),'periods left:',good)
