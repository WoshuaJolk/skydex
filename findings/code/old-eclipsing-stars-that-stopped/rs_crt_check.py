"""Did RS Crateris ever eclipse? Cook (2023, JAVSO 51, 170) says yes, every 0.8272 days until about 1970. Search of all Harvard plates of 1888-1953 at his period and at the listed one. Run: uv run --with numpy,pandas python rs_crt_check.py"""
import numpy as np,pandas as pd
d=pd.read_csv('rs_crt_plates.csv'); rng=np.random.default_rng(4)
def scan(t,y,fr,ws=(.04,.08,.13)):      # strongest dip of any width in ws (parts of a period), at any phase, for every frequency
    b=0
    for f in fr:
        p=(t*f)%1; s=np.argsort(p); q=np.r_[p[s],p[s]+1]; c=np.r_[0,np.cumsum(np.r_[y[s],y[s]])]; a=np.arange(len(s))
        for w in ws: j=np.searchsorted(q,p[s]+w); b=max(b,((c[j]-c[a])/np.sqrt(np.maximum(j-a,5))).max())
    return b/np.std(y)
Z=lambda y:np.clip(y,-.6,2.5)-np.clip(y,-.6,2.5).mean()
for n,(a,b) in {'all plates 1888-1953':(0,9e9),'1929-1948 only':(2425613,2432917)}.items():
    q=d[(d.hjd>a)&(d.hjd<b)]; t,y=q.hjd.values,q.off.values; print(n,len(t),'plates')
    for P in (.8168,.8272):
        fr=np.arange(1/P/1.002,1/P*1.002,1/np.ptp(t)/4); r=scan(t,Z(y),fr); sh=max(scan(t,Z(rng.permutation(y)),fr) for _ in range(20)); near=fr[np.abs(fr*P-1)<2e-4]; o=[]
        for D in (.7,.35,.25): x=np.abs((t/P+.3)%1-.5); o.append('%.2f mag -> %.1f'%(D,scan(t,Z(y+D*np.clip(1-x/.065,0,None)),near)))      # V-shaped dip planted, 0.13 of a period wide
        print('   within 0.2%% of %.4f d: strength %.1f, best of 20 shuffled sets %.1f; planted dips: %s'%(P,r,sh,', '.join(o)))
