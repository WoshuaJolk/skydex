import sys;sys.path.insert(0,'work')
from ts import *
import pandas as pd
def summ(R):
    l=np.array([r[0] for r in R]);f=np.array([r[2] for r in R]);s=np.array([r[3] for r in R])
    def b(a,c):
        q=(l>a)&(l<c)&(s>0)&np.isfinite(f)
        if q.sum()<2: return np.nan,np.nan
        m=np.median(f[q]);M=1.5*np.median(abs(f[q]-m));q2=q&(abs(f-m)<5*np.maximum(s,M));w=1/s[q2]**2;v=(w*f[q2]).sum()/w.sum()
        ch=max(1,((f[q2]-v)**2*w).sum()/max(q2.sum()-1,1)); return v,np.sqrt(ch/w.sum())
    B=dict(Y=(1.03,1.10),J=(1.24,1.31),jd=(1.36,1.46),H=(1.55,1.62),hd=(1.66,1.85),K=(2.04,2.14),kd=(2.2,2.4),L=(3.1,3.5),M=(3.95,4.2),W=(4.4,4.8))
    return {k:b(*v) for k,v in B.items()}
if __name__=='__main__':
    for a in sys.argv[1:]:
        nm,ra,de,pa,pd_=a.split(','); R=run(nm,float(ra),float(de),float(pa),float(pd_)); print(' '.join('%s %.0f±%.0f'%(k,*v) for k,v in summ(R).items()),flush=True)
