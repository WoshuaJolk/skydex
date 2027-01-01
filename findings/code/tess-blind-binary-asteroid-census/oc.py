import os
import sys,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep
num=sys.argv[1]; secs=sys.argv[2].split(','); Ps=[float(x) for x in sys.argv[3].split(',')]
D={s:rep.prep(f'data/lc/{num}_s{s}.npz',num)[:2] for s in secs}
def dips(t,r,P):
    ph=(t/P)%1; g=np.linspace(0,1,400,endpoint=False)
    p=np.array([r[np.abs(((ph-x+.5)%1)-.5)<0.03].mean() for x in g]); i=int(np.argmax(p))
    m=np.abs(((g-g[i]+.5)%1)-.5)>0.3; j=np.where(m)[0][int(np.argmax(p[m]))]
    return g[i],p[i],g[j],p[j]
for Ph in Ps:
    P=Ph/24; out=[]
    for s,(t,r) in D.items():
        a,da,b,db=dips(t,r,P); out.append((s,round(a,3),round(da,3),round(b,3),round(db,3)))
    # phases of both dips folded mod 0.5 (primary/secondary ambiguity)
    h=np.array([x[1]%0.5 for x in out]); c=np.angle(np.exp(4j*np.pi*h).mean())/(4*np.pi)%0.5
    res=(((h-c)+0.25)%0.5-0.25)*Ph
    print(Ph,'per-sector deeper/other dip phase:',out,' O-C (h, mod half orbit):',np.round(res,2),'rms',round(float(np.sqrt((res**2).mean())),2))
