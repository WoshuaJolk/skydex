# what would more data do? run: fut.py case
import sys; case=sys.argv[1]; sys.argv=['x','h']
from odds import *
rng=np.random.default_rng(8); J=lambda y,m,d:float(np.datetime64(f'{y}-{m:02d}-{d:02d}','D').astype(int))+2440587.5
ex={'none':[], 'feros':[J(2017,4,3)+k for k in(0,3,4,5)]+[J(2018,7,31)+k for k in range(16)],
 'n20':[J(2027,m,5+7*k) for m in(4,6,8,9,10) for k in range(2)]+[J(2028,m,5+7*k) for m in(4,6,8,9,10) for k in range(2)],
 'n40':[J(2027,m,3+6*k) for m in(4,6,8,9,10) for k in range(4)]+[J(2028,m,3+6*k) for m in(4,6,8,9,10) for k in range(4)],
 'n60':[J(y,m,3+6*k) for y in(2027,2028,2029) for m in(4,6,8,9,10) for k in range(4)]}[case]
T=np.r_[t,ex]; ns=len(ex); M=mat(post); 
if ns:
    # FEROS and new nights get their own zero point (new HARPS nights share the 2015+ one); FEROS noise 20 m/s, HARPS nights 16 m/s
    M=np.r_[M,np.zeros((ns,2))] if case=='feros' else np.r_[M,np.c_[np.zeros(ns),np.ones(ns)]]
    if case=='feros': M=np.c_[M,np.r_[np.zeros(len(t)),np.ones(ns)]]
C,K,q=curves(PO,T,8000); D=C[:5000]; S=np.r_[s,np.full(ns,12. if case=='feros' else 3.)]; a=[];b=[]
for i in range(150):
    n=np.r_[rng.normal(0,np.hypot(s,14)),rng.normal(0,np.hypot(S[len(t):],14))]; a.append(odds(n,D,M,S)[0]); b.append(odds(n+C[5000+rng.integers(3000)],D,M,S)[0])
a,b=map(np.array,(a,b)); print(case,ns,'no planet 16/50/84',np.round(np.percentile(a,[16,50,84]),1),'planet',np.round(np.percentile(b,[16,50,84]),1),'| share planet >3: %.2f, no planet < -3: %.2f, no planet >3 %.3f'%((b>3).mean(),(a<-3).mean(),(a>3).mean()))
