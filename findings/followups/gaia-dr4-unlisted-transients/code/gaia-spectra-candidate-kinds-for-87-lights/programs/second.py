"""The second program's rule. Ia or other: margin of at least 5 in both fits (the second allows much more stray light); none: at least 10 in both and the light grows again after fading, or at least 18 in both; else unclear."""
import sys,csv,json,os,time; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,warnings; warnings.filterwarnings('ignore')
def again(G):
    G=[g for g in G if np.isfinite(g)]; return any(G[i]/G[j]>=1.3 and G[k]/G[j]>=1.3 for j in range(1,len(G)-1) for i in range(j) for k in range(j+1,len(G)))
def rule(a,b,rise):
    lo=np.minimum(a,b)
    return 'Ia' if lo[0]>=5 else 'other' if lo[1]>=5 else 'none' if lo[2]>=18 or (lo[2]>=10 and rise) else 'unclear'
def read(P,S):
    import fit
    P=sorted(P,key=lambda p:-p['y'].sum()/np.sqrt((p['s']**2).sum()))[:fit.MAXP]; P=sorted(P,key=lambda p:p['t']); P=[dict(day=round(p['t']-P[0]['t'],2),y=p['y'],s=p['s'],band=p['band'],Q=p['Q'],G=float(p['G']) if p['G'] else np.nan) for p in P]
    ms=[S.mask(p) for p in P]; V=S.prep(P,ms,S.STD); a=S.m(S.abc(V)); b=S.m(S.abc(S.prep(P,ms,S.STR))); r=again([p['G'] for p in P]); o=dict(word=rule(a,b,r),a=[round(float(x),1) for x in a],b=[round(float(x),1) for x in b],again=bool(r))
    if o['word'] in('Ia','other'):
        R=S.fit(V,S.FI); k=S.clsI[R[:,0].astype(int)]; R=R[k if o['word']=='Ia' else ~k]; p=np.exp(R[:,2]-S.logsumexp(R[:,2])); z=float((p*R[:,1]).sum()); o.update(z=round(z,4),dz=round(float(np.sqrt(max((p*R[:,1]**2).sum()-z*z,0))),4)); n={}
        for x,q in zip(R,p): c=S.TT[int(x[0])]['type']; n[c]=n.get(c,0)+float(q)
        o['types']={c:round(q,2) for c,q in sorted(n.items(),key=lambda x:-x[1])[:3]}
    return o
