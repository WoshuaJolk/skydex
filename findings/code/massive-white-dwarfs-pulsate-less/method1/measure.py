# measure.py: same-visit variance per star in G, BP, RP (Measurement and Amendment 1). In: lc/*.parquet, stars.parquet. Out: meas.parquet
# x = (m_j+1 - m_j)/sqrt(e_j^2+e_j+1^2) for neighbouring transits less than 0.5 d apart; W = trimmed mean of x^2 (top 10% dropped) / Gaussian factor; e2 = median of (e_j^2+e_j+1^2)/2
import glob,os,numpy as np,pandas as pd
from scipy.stats import norm
H=os.path.dirname(os.path.abspath(__file__))+'/'; TR=.10
def factor(n):   # expectation of the trimmed mean of chi2_1 when the top k of n are dropped: large-n value, corrected for finite n by simulation
    return FN[n]
rng=np.random.default_rng(1); FN={}
for n in range(8,400): 
    if n<80 or n%10==0: x=np.sort(rng.standard_normal((6000,n))**2,axis=1); k=int(np.ceil(n*(1-TR))); FN[n]=x[:,:k].mean()
    else: FN[n]=FN[n-1]
def star(m,e,t):
    ok=np.isfinite(m)&np.isfinite(e)&(e<1); m,e,t=m[ok],e[ok],t[ok]
    if len(m)<9: return np.nan,np.nan,0
    q=np.diff(t)<.5; v=(e[1:]**2+e[:-1]**2)[q]; x=(np.diff(m)[q])**2/v; n=len(x)
    if n<8: return np.nan,np.nan,n
    k=int(np.ceil(n*(1-TR))); return np.sort(x)[:k].mean()/FN[min(n,399)],np.median(v)/2,n
if __name__=='__main__':
    R=[]; seen=set()
    for f in sorted(glob.glob(H+'lc/*.parquet')):
        d=pd.read_parquet(f); d=d[~d.source_id.isin(seen)]
        if len(d)==0: continue
        seen|=set(d.source_id); d=d.drop_duplicates(['source_id','t']).sort_values(['source_id','t'],kind='stable')
        s=d.source_id.values; c=np.r_[0,np.flatnonzero(np.diff(s))+1,len(s)]; A={k:d[k].values.astype('f8') for k in ('t','g','eg','bp','ebp','rp','erp')}
        for i,j in zip(c[:-1],c[1:]):
            r=[s[i],j-i]
            for b in ('g','bp','rp'): r+=star(A[b][i:j],A['e'+b][i:j],A['t'][i:j])
            R.append(r)
    X=pd.DataFrame(R,columns=['source_id','ntr']+[k+b for b in ('g','bp','rp') for k in ('W','E2','D')]); print('stars',len(X),'unique',X.source_id.nunique()); X.to_parquet(H+'meas.parquet')
