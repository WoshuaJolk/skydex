"""Which star of a close pair carries the H-alpha line?  pairfit.py PAIRS.csv FITS.jsonl ... -> prints and writes dl/pairfit.csv
For each visit the pair's along-scan separation w = dE sin(psi) + dN cos(psi) (Marquart 2026, with its relative motion) is known. If a share q of the line light comes from the fainter star, the line sits (q - f/(1+f)) w from the
common light. Fit D = c + b w + b2 w_perp: q = b + f/(1+f). w_perp (the pair turned by 90 degrees) is the built-in control: b2 must be zero."""
import sys,json,numpy as np,pandas as pd
def fitpair(r,p,corr=None):
    M=np.array(r['meta'],float); a=M[:,0]; t=M[:,4]; d=np.array(r['d']); e=np.array(r['e']); 
    if corr is not None: d=d-corr
    yr=t/365.25+2010.0-p.tref   # Gaia days since 2010.0; tref in years
    x=p.dra+np.nan_to_num(p.mu_ra)*yr; y=p.ddec+np.nan_to_num(p.mu_dec)*yr; w=x*np.sin(a)+y*np.cos(a); v=y*np.sin(a)-x*np.cos(a)
    z=np.abs(d-np.median(d))/e; sg=1.48*np.median(z); W=1/(e*sg)**2/(1+(z/sg/4)**2); A=np.c_[np.ones(len(d)),w,v]; 
    for _ in range(3):
        C=np.linalg.inv(A.T@(A*W[:,None])); b=C@(A.T@(d*W)); res=(d-A@b)/e; sg=1.48*np.median(np.abs(res)); W=1/(e*sg)**2/(1+(res/sg/4)**2)
    s=np.sqrt(np.diag(C)); return b[1],s[1],b[2],s[2],w,len(d)
if __name__=='__main__':
    P=pd.read_csv(sys.argv[1],dtype={'source_id':str}); P=P[P.cls.isin(['pair','near_floor'])].set_index('source_id'); L=[]; C={}; import glob
    for f in (sys.argv[3:] if False else glob.glob('dl/*.corr.jsonl')):
        for l in open(f): i,j,c=json.loads(l); C[i]=(j,c)
    for f in sys.argv[2:]:
        for l in open(f):
            r=json.loads(l)
            if 'err' in r or r['t']!=r['s'] or r['t'] not in P.index: continue
            p=P.loc[r['t']]; cor=None
            if r['t'] in C and len(C[r['t']][0])==len(r['i']): cor=np.array(C[r['t']][1])
            b,sb,b2,sb2,w,n=fitpair(r,p,cor); rs=np.mean(r['resp']); q0=p.f/(1+p.f); L.append(dict(id=r['t'],corr=cor is not None,g=p.g,rho=p.rho,pa=p.pa,f=p.f,n=n,height=r['height'],resp=rs,b=b,sb=sb,b2=b2,sb2=sb2,q=b/rs+q0,sq=sb/rs,sig1=(b/rs+q0)/(sb/rs),sig2=(1-q0-b/rs)/(sb/rs)))
    d=pd.DataFrame(L); d.to_csv('dl/pairfit.csv',index=False); print(d.round(3).to_string())
