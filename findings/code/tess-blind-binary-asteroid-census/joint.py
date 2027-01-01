import os
"""Joint multi-year period: all sectors of one asteroid together, v2 paired-dip statistic over a fine grid."""
import sys,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep, esearch as E
num=sys.argv[1]; secs=sys.argv[2].split(','); P0=float(sys.argv[3]); half=float(sys.argv[4])
T=[];R=[]
for s in secs:
    t,r,_,_=rep.prep(f'data/lc/{num}_s{s}.npz',num); T.append(t); R.append(r/E.robust_sd(r))
t=np.concatenate(T); r=np.concatenate(R); sd=1.0; rf=1.0
base=t.max()-t.min(); dP=0.02*(P0/24)**2/base   # phase drift 0.02 over the baseline
Ps=np.arange(P0/24*(1-half),P0/24*(1+half),dP)
S=np.array([E.pair_stat(t,r,P,sd,rf,widths=(0.05,0.08))[0] for P in Ps])
o=np.argsort(-S); top=[]
for i in o:
    if all(abs(Ps[i]-Ps[j])>3*dP for j in top): top.append(i)
    if len(top)==5: break
print(json.dumps({'num':num,'n_trials':len(Ps),'baseline_d':base,'top':[(round(Ps[i]*24,6),round(float(S[i]),2)) for i in top]}))
np.save(f'scan_{num}.npy',np.vstack([Ps*24,S]))
