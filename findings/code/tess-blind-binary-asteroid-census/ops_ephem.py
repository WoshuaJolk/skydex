import os
import sys,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep, esearch as E
T=[];R=[]
for s in (42,43,62,81):
    t,r,_,_=rep.prep(f'data/lc/2736_s{s}.npz','2736'); T.append(t); R.append(r/E.robust_sd(r))
t=np.concatenate(T); r=np.concatenate(R)
Ps=np.linspace(18.7846,18.7856,201)/24
def best(t,r):
    S=[E.pair_stat(t,r,P,1,1,widths=(0.05,0.08))[0] for P in Ps]; return Ps[int(np.argmax(S))]
P=best(t,r); rng=np.random.default_rng(3); bs=[]
for _ in range(40):
    i=rng.integers(0,len(t),len(t)); bs.append(best(t[i],r[i]))
sP=float(np.std(bs))*24
# deeper dip epoch near the s81 midpoint
ph=(t/P)%1; g=np.linspace(0,1,800,endpoint=False)
prof=np.array([r[np.abs(((ph-x+.5)%1)-.5)<0.03].mean() for x in g]); f=g[int(np.argmax(prof))]
m2=np.abs(((g-f+.5)%1)-.5)>0.3; f2=g[m2][int(np.argmax(prof[m2]))]
n=np.round(3520.0/P - f); T0=(n+f)*P
print(json.dumps({'P_h':P*24,'P_err_h':sP,'T0_btjd':T0,'second_dip_phase_offset':float((f2-f)%1),'prof_depths':[float(prof.max()),float(prof[m2].max())]}))
