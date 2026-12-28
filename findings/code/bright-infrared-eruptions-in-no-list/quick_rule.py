"""The quick rule: finds a jump of light in WISE's pictures summed over years (unWISE, 4.6 micrometers, every fourth row of pixels).
D = one array for each yearly sum, same rows and columns. jumps(D) -> list of (row, column, span, height, height against the scatter).
E_k = light of span k by itself = (N_k S_k - N_(k-1) S_(k-1)) / (N_k - N_(k-1)), N = number of WISE visits in a sum (about two a year).
Before = all spans before k, late = spans that begin 3 years or more after k. J = E_k minus the largest before.
A place counts if J > 3000 and J > 4 x (largest minus smallest of before and late + 5% of the largest of them), and no late span exceeds the largest before by more than J/2."""
import numpy as np
from scipy.ndimage import maximum_filter,median_filter,uniform_filter1d
VISITS=dict(allwise=2,neo1=4,neo2=6,neo3=8,neo4=10,neo5=12,neo6=14,neo7=16,neo8=18,neo9=20,neo11=23); END=dict(allwise=2011,**{'neo%d'%i:2013.95+i for i in range(1,12)}); ALL=list(VISITS)
def level(A): return median_filter(A,size=(1,65),mode='nearest')   # background: median along the row in 65 pixels
def spans(D,vs=ALL):
    S=[uniform_filter1d(np.nan_to_num(D[v]-level(np.nan_to_num(D[v]))).astype(float),3,axis=1) for v in vs]
    return np.array([S[0]]+[(VISITS[b]*S[i+1]-VISITS[a]*S[i])/(VISITS[b]-VISITS[a]) for i,(a,b) in enumerate(zip(vs[:-1],vs[1:]))])
def jumps(D,vs=ALL,flux=3000,q=4.):
    E=spans(D,vs); out=[]
    for k in range(1,len(vs)):
        L=[j for j in range(k+1,len(vs)) if END[vs[j-1]]>=END[vs[k]]+2.9]; b=E[:k].max(0); J=E[k]-b; o=E[[*range(k),*L]]; hi=o.max(0); R=hi-o.min(0) if len(o)>1 else 0*hi; ok=(J>flux)&(J>q*(R+.05*np.maximum(hi,0)))
        if L: ok&=E[L].max(0)-b<J/2
        P=np.where(ok,J,0)
        for y,x in np.argwhere(ok&(P==maximum_filter(P,size=(5,13)))): out.append((int(y),int(x),vs[k],float(J[y,x]),float(J[y,x]/(R[y,x]+.05*max(hi[y,x],1)+1))))
    G=[]
    for j in sorted(out,key=lambda q:-q[3]):
        if all((j[0]-a[0])**2*16+(j[1]-a[1])**2>64 for a in G): G.append(j)
    return G
