"""The exact rule on the single measurements at one place: new() is the rule we used (version C), old() an earlier one. m times, x distance from the place in arcsec, w W2, al W2 in AllWISE; rows within at least 25 arcsec."""
import numpy as np
def prep(m,x,w,al):
    o=np.argsort(m); m,x,w,al=m[o],x[o],w[o],al[o]; v=np.r_[0,np.cumsum(np.diff(m)>30)]; n=v[-1]+1; ok=~(al-w<2); return m,x,w,ok,v,n,np.array([np.median(m[v==k]) for k in range(n)])
ne=lambda m,s:len(np.unique(m[s]))
def old(m,x,w,al):
    m,x,w,ok,v,n,med=prep(m,x,w,al)
    for k in range(n):
        s=(v==k)&(x<=2.5)&(w<=8.5)&ok; b=ne(m,s)
        if b>=4 and b>=.5*ne(m,(v==k)&(x<=27)):
            if med[k]-m[0]<150: return 'no visit before'
            nr=(x<=3)&(w<=np.median(w[s])+3)
            return 'lost' if any(np.sum(nr&(v==j))>=2 for j in range(n) if j<k or med[j]>med[k]+1095) else 'kept'
    return 'faint'
def neighbor(m,x,w,v,j): return ne(m,(v==j)&(x>3)&(x<=10)&(w<=6))>=2
def new(m,x,w,al):
    """-> result, reason, brightest visit (median time), W2 there"""
    m,x,w,ok,v,n,med=prep(m,x,w,al); cov=np.array([ne(m,(v==k)&(x<=27)) for k in range(n)]); U=[k for k in range(n) if cov[k]>=4]
    if not U: return 'faint','',None,None
    t0=min(m[v==U[0]]); star=np.array([neighbor(m,x,w,v,k) for k in range(n)])
    def bright(burnt):
        B={}
        for k in U:
            s=(v==k)&(x<=2.5)&(w<=8.5)&ok; b=ne(m,s); h=(v==k)&(x<=5)&(w<=5)&ok
            if burnt and ne(m,h)>=3: B[k]=np.median(w[h])
            elif b>=4 and b>=.5*cov[k]: B[k]=np.median(w[s])
        return B
    B=bright(True)
    if not B: return 'faint','',None,None
    a=min(B); forbid=sum(star[k] for k in U if med[k]<med[a] or med[k]>med[a]+1461)>=2
    if forbid:
        B=bright(False)
        if not B: return 'faint','',None,None
        a=min(B)
    if med[a]-t0<150: return 'no visit before','',None,None
    p=min((k for k in B if med[k]<=med[a]+1095),key=lambda k:B[k]); c={j:np.sum((v==j)&(x<=3)&(w<=B[p]+3))>=2 for j in U}; b4=[j for j in U if j<a]; free=b4[-1] if not forbid and len(b4)>=2 and med[a]-med[b4[-1]]<250 and not any(c[j] for j in b4[:-1]) else None
    r=(float(med[p]),float(B[p]))
    if any(c[j] for j in b4 if j!=free): return 'lost','before',*r
    late=[j for j in U if med[j]>med[p]+1095]
    if any(c[j] for j in late): return 'lost','later',*r
    return 'kept','tested' if late else 'not tested',*r
def false(m,e,n,w,x,al,t):
    """definition in PLAN.md, version C; e, n offsets in arcsec from the place, t time of the brightest visit"""
    o=np.argsort(m); m,e,n,w,x=m[o],e[o],n[o],w[o],x[o]; v=np.r_[0,np.cumsum(np.diff(m)>30)]; V=[k for k in range(v[-1]+1) if ne(m,(v==k)&(x<=27))>=8]
    if V and np.mean([neighbor(m,x,w,v,k) for k in V])>=.9: return 'beside a burnt-out star'
    s=np.where((abs(m-t)<=30)&(w<=8.5)&(x<=5))[0]
    if not any(len(np.unique(m[s[np.hypot(e[s]-e[i],n[s]-n[i])<=2]]))>=4 for i in s): return 'no clump'
    return ''
