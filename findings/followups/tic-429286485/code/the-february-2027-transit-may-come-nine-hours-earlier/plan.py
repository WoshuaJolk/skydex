# coming transits for each pattern, and how often five visits like these pick the wrong pattern
import io,contextlib,json,sys,numpy as np
sys.argv=['x','ours']
with contextlib.redirect_stdout(io.StringIO()): import pat as P
n=P.n; NF=87
def basis(Pm,m): w=2*np.pi*P.P0/Pm; return np.column_stack([np.ones(len(m)),m,np.sin(w*m),np.cos(w*m)])
def scan(t,e,grid):
    X=[];F=[];A=[]
    for Pm in grid: M=basis(Pm,n)/e[:,None]; c=np.linalg.lstsq(M,t/e,rcond=None)[0]; X.append(((t/e-M@c)**2).sum()); F.append((basis(Pm,np.array([float(NF)]))@c)[0]); A.append(np.hypot(c[2],c[3])*1440)
    return np.array(X),np.array(F),np.array(A)
for nm,D in(('ours',P.ours()),('entry',P.EN)):
    e=np.hypot(D[:,2],4)/1440; g=1/np.arange(1/8000,1/35,1/1500000); X,F,A=scan(D[:,1],e,g); i=np.where((X[1:-1]<X[:-2])&(X[1:-1]<X[2:]))[0]+1; b=X.min(); print(nm,'with 4 min extra scatter, patterns from 35 to 8000 d within 4 of the best:'); 
    for j in sorted(i,key=lambda j:-g[j]):
        if X[j]<b+4: print('   %.0f d chi2 %.1f shifts %.0f min, Feb 2027 %s'%(g[j],X[j],A[j],P.utc(F[j])))
print('coming transits (middle, UTC, as seen from Earth) for the three slow patterns, our times'); D=P.ours(); e=np.hypot(D[:,2],4)/1440
for m in range(84,101,1): print('cycle %d:'%m,' | '.join(P.utc((basis(Pm,np.array([float(m)]))@np.linalg.lstsq(basis(Pm,n)/e[:,None],D[:,1]/e,rcond=None)[0])[0]) for Pm in(1070.,1358.,1581.)))
h=np.random.default_rng(3); g=1/np.arange(1/6000,1/300,1/250000); bad=amb=0; N=400
for k in range(N):
    Pm=np.exp(h.uniform(np.log(500),np.log(3000))); a=130/1440; ph=h.uniform(0,6.28); w=2*np.pi*P.P0/Pm; f=lambda m:3033.411+P.P0*m+a*np.sin(w*m+ph); t=f(n)+h.normal(0,1,len(n))*e; X,F,A=scan(t,e,g); ok=A<600; X=np.where(ok,X,1e9); b=X.argmin(); bad+=abs(F[b]-f(NF))>1/24; k9=X<X[b]+4; amb+=np.ptp(F[k9])>2/24
print('fake planets with one sine pattern of 130 min, 500 to 3000 d: best pattern misses the next visit by more than 1 h in %.0f%%; patterns within 4 of the best disagree by more than 2 h in %.0f%% (of %d)'%(100*bad/N,100*amb/N,N))
