"""Vet step: eclipse shape. Fold at P (spin removed as in the rule); R = spread (p90-p10) of the binned fold
outside both dip windows divided by the mean dip depth. Eclipses: flat outside, R small. Rotation-like: R ~ 1."""
import sys,json,numpy as np
sys.path.insert(0,'.'); import blind
sp=json.load(open('./spin.json'))
def shape(num,P,s):
    d,_=blind.prep(f'./lc/{num}_s{s}.npz',sp.get(num))
    if d is None: return None
    t,r,Ps,sd=d; pk=blind.peaks(t,r,Ps,fixed=(P*0.985,P*1.015),top=1)[0]; f,wd=pk['phase']; Pd=pk['P']/24
    ph=(t/Pd)%1; b=np.floor(ph*50).astype(int); fb=np.array([np.median(r[b==k]) if (b==k).sum()>3 else np.nan for k in range(50)])
    c=(np.arange(50)+0.5)/50
    ind=lambda g,w: np.abs(((c-g+0.5)%1)-0.5)<w
    dip=ind(f,wd/2)|ind((f+0.5)%1,wd/2); far=~(ind(f,wd)|ind((f+0.5)%1,wd))
    depth=np.nanmean(r[(np.abs(((ph-f+0.5)%1)-0.5)<wd/2)|(np.abs(((ph-(f+0.5)%1+0.5)%1)-0.5)<wd/2)])
    spread=np.nanpercentile(fb[far],90)-np.nanpercentile(fb[far],10)
    return round(spread/depth,2) if depth>0 else 9.9
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,P,ss=a.split(':'); print(n,P,[(int(s),shape(n,float(P),int(s))) for s in ss.split(',')])
