"""free_orbit.py [N]: second, separately written version of the registered test for the 141 stars.
Fits an orbit of any period, shape and tilt to the visits; "moves as claimed" = gain in chi2 above 234 near the claimed period, no better fit
elsewhere (by 9), size within 0.7 to 1.3 of the predicted range. Compares with results.csv. N = number of processes (default 4). About 5 minutes with 4."""
import sys,math,numpy as np
import check as K
from concurrent.futures import ProcessPoolExecutor
fl=K.fl; ES=(0.,.2,.4,.6,.8); YR=365.25
def sing(x): return float(np.linalg.svd(x.reshape(2,2))[1][0])
def grid(s,Ps,nT=12):
    out=[]; e=np.array([x for x in ES for _ in range(nT if x else 1)]); f=np.array([k/nT for x in ES for k in range(nT if x else 1)]); I=1e-9*np.eye(4)
    for P in Ps:
        T=f*P; E=K.kepler(2*np.pi*(s.jd-2457000.-T[:,None])/P,e[:,None]); X=np.cos(E)-e[:,None]; Y=np.sqrt(1-e*e)[:,None]*np.sin(E); k=np.stack([s.c*X,s.s*X,s.c*Y,s.s*Y],-1)*s.W[:,None]; k=k-np.einsum('ij,njk->nik',s.Q,np.einsum('ij,nik->njk',s.Q,k)); N=np.einsum('nij,nik->njk',k,k)+I; b=np.einsum('nij,i->nj',k,s.y); g=(b*np.linalg.solve(N,b[...,None])[...,0]).sum(-1); out.append(np.column_stack([g,np.full(len(e),P),e,T]))
    return np.concatenate(out)
def refine(s,p0,lo,hi):
    """pattern search in P,e,T"""
    g,P,e,T=p0; dP,de,dT=.02*P,.08,.05*P
    f=lambda P,e,T: (lambda q:(float(q[1]@np.linalg.solve(q[0]+1e-9*np.eye(4),q[1]))))(s.orbit(P,e,2457000.+T))
    for _ in range(120):
        imp=False
        for d in((dP,0,0),(-dP,0,0),(0,de,0),(0,-de,0),(0,0,dT),(0,0,-dT),(dP,0,dT),(-dP,0,-dT),(dP,0,-dT),(-dP,0,dT)):
            q=(min(max(P+d[0],lo),hi),min(max(e+d[1],0),.85),T+d[2]); v=f(*q)
            if v>g+1e-6: g,P,e,T=v,*q; imp=True
        if not imp:
            dP,de,dT=dP/2,de/2,dT/2
            if dP<1e-4*P: break
    return g,P,e,T
def job(a):
    name,P2,eP2=a
    s=K.Star(name); Pg=1/np.arange(1/6000,1/30,.15/max(1000,np.ptp(s.jd)))
    # noise from the best model of any kind
    j=max(s.floor,.01); s.setnoise(j)
    for it in range(8):
        g=grid(s,Pg,10); b=g[g[:,0].argmax()]; T0=2457000.+b[3]; N,q=s.orbit(b[1],b[2],T0); E=K.kepler(2*np.pi*(s.jd-T0)/b[1],b[2]); X,Y=np.cos(E)-b[2],math.sqrt(1-b[2]**2)*np.sin(E); y=s.w-np.column_stack([s.c*X,s.s*X,s.c*Y,s.s*Y])@np.linalg.solve(N+1e-9*np.eye(4),q); y=y-s.A@np.linalg.lstsq(s.A*s.W[:,None],y*s.W,rcond=None)[0]
        c=(s.chi-b[0])/(s.n-12); jn=max(.01,j*math.sqrt(max(c,1e-4))); far=s.ok&(abs(y)>5*np.hypot(s.e,max(j,jn)))
        if far.any(): s.ok=s.ok&~far       # a visit far from the best orbit is dropped
        elif abs(jn-j)<.03*j: break
        j=jn; s.setnoise(j)
    dP=max(.1*P2,3*min(eP2 if eP2==eP2 else 0,.3*P2)); lo,hi=P2-dP,P2+dP; g=grid(s,Pg,12); o=np.argsort(-g[:,0]); top=[]; 
    for i in o:
        if len(top)<4 and all(abs(math.log(g[i,1]/t[1]))>.03 for t in top): top.append(g[i])
    bf=max((refine(s,t,30,6000) for t in top),key=lambda x:x[0]); w=grid(s,1/np.linspace(1/hi,1/lo,max(5,int((1/lo-1/hi)*np.ptp(s.jd)/.08)+2)),14); o=np.argsort(-w[:,0])[:40:10]; bw=max((refine(s,w[i],lo,hi) for i in o),key=lambda x:x[0]); 
    if bw[0]>bf[0]: bf=bw
    pk={}; 
    for x in g: pk[x[1]]=max(pk.get(x[1],0),x[0])
    ok=[p for p,v in pk.items() if v>bf[0]-9]+[bf[1]]; N,b=s.orbit(bw[1],bw[2],2457000.+bw[3]); aw=sing(np.linalg.solve(N,b))
    return dict(star=name,floor=round(j,4),chi_line=round(s.chi,1),gw=round(bw[0],1),gf=round(bf[0],1),Pw=round(bw[1],1),aw=round(aw,4),Pf=round(bf[1],1),Plo=round(min(ok)),Phi=round(max(ok)))
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 4; R={r['star']:r for r in K.rd('results.csv')}; n=both=seen=0
    with ProcessPoolExecutor(N) as ex:
        for c,q in zip(K.C,ex.map(job,[(c['star'],fl(c['P2_d']),fl(c['P2_err'])) for c in K.C])):
            r=R[c['star']]; m=q['gw']>234 and q['gw']>=q['gf']-9 and .7*fl(r['predicted_low_mas'])<=q['aw']<=1.3*fl(r['predicted_high_mas']); n+=1; seen+=m; both+=m and r['verdict']=='seen'
            print(c['star'],'| gain near the claimed period',q['gw'],'(first program',r['gain_in_window']+')','| anywhere',q['gf'],'| size',q['aw'],'mas (',r['size_mas'],')','|','moves as claimed' if m else '-','|',r['verdict'],flush=True)
    print(f'moves as claimed: {seen} of {n} here, {sum(r["verdict"]=="seen" for r in R.values())} in results.csv, {both} in both')
