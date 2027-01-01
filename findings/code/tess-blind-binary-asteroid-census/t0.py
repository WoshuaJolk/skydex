import os
"""Time of the deeper dip in a sector, at a fixed period (bootstrap error)."""
import sys,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep
fn,num,P=sys.argv[1],sys.argv[2],float(sys.argv[3])/24
t,r,Ps,sd=rep.prep(fn,num)
def deep(t,r):
    ph=(t/P)%1; g=np.linspace(0,1,400,endpoint=False); w=0.06
    s=[r[np.abs(((ph-f+.5)%1)-.5)<w/2].mean() for f in g]; return g[int(np.argmax(s))],max(s)
f,d=deep(t,r); rng=np.random.default_rng(1); bs=[]
for _ in range(200):
    i=rng.integers(0,len(t),len(t)); bs.append(deep(t[i],r[i])[0])
bs=np.array(bs); e=np.std(((bs-f+.5)%1)-.5)
n0=np.round((t.mean()/P)-f); T0=(n0+f)*P   # epoch near the middle of the sector
print(json.dumps({'T0_btjd':T0,'T0_err_h':e*P*24,'depth':d,'t_range':[float(t.min()),float(t.max())]}))
